#!/usr/bin/env python3
"""跨账号工作区同步：对 ~/github/<account>/ 下全部本地克隆做 git 体检与快进同步。

arena 组织有 arena.py 的清单级同步（含归档 lane 语义），本工具是其补集：
面向全部 6 个账号做统一的 git 卫生——fetch、干净且仅落后时 --ff-only、
报告脏仓/领先/分叉/无 upstream 与目录碎片。对 arena 仓同样安全（语义一致）。

用法：
  python3 scripts/sync_workspace.py                  # fetch + 体检 + 干净落后仓快进
  python3 scripts/sync_workspace.py --dry-run        # 只报告，不写
  python3 scripts/sync_workspace.py --clone-missing  # 顺带补齐缺失克隆
  python3 scripts/sync_workspace.py --workspace ~/github

纪律（与 arena-index AGENTS.md 红线一致）：
  只快进，绝不自动合并；脏、领先、分叉的仓留给人工。
"""
import argparse
import subprocess
from concurrent.futures import ThreadPoolExecutor
import sys
from pathlib import Path

ACCOUNTS = ["holtwood", "holtwood-arena", "holtwood-forks",
            "holtwood-genomics", "holtwood-projects", "holtwood-systems"]
# 账号目录下合法的非仓库条目（目前仅 arena 的 groups/ 软链视图）
ACCOUNT_DIR_WHITELIST = {"holtwood-arena": {"groups", ".agents"}}


def git(repo: Path, *args) -> str | None:
    p = subprocess.run(["git", "-C", str(repo)] + list(args),
                       capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else None


def classify(behind, ahead, dirty):
    """arena.py 同款分类：dirty 优先，其次分叉/领先/落后。"""
    if behind is None or ahead is None:
        return "no-upstream"
    if dirty:
        return "dirty"
    if ahead and behind:
        return "diverged"
    if ahead:
        return "ahead"
    if behind:
        return "behind"
    return "clean"


def inspect_repo(repo: Path) -> dict:
    out = {"path": repo, "state": "unknown", "detail": ""}
    if git(repo, "rev-parse", "--verify", "HEAD") is None:
        out["state"] = "broken"
        return out
    upstream = git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}")
    behind = ahead = None
    if upstream:
        counts = git(repo, "rev-list", "--left-right", "--count", "HEAD...@{upstream}")
        if counts:
            ahead, behind = (int(x) for x in counts.split())
    dirty = bool(git(repo, "status", "--porcelain"))
    out["state"] = classify(behind, ahead, dirty)
    out["upstream"] = upstream
    if ahead or behind:
        out["detail"] = f"ahead={ahead} behind={behind}"
    # 目录名与 origin 仓名一致性（§10：本地目录与 origin 同步）
    url = git(repo, "remote", "get-url", "origin")
    if url:
        name = url.rstrip("/").removesuffix(".git").rsplit("/", 1)[-1]
        if name != repo.name:
            out["detail"] += f" [目录名≠origin: {name}]"
    return out


def sync(workspace: Path, dry_run: bool, clone_missing: bool) -> int:
    rows, debris, missing, repos = [], [], [], []
    for acct in ACCOUNTS:
        acct_dir = workspace / acct
        if not acct_dir.is_dir():
            continue
        whitelist = ACCOUNT_DIR_WHITELIST.get(acct, set())
        for entry in sorted(acct_dir.iterdir()):
            if entry.name in whitelist or entry.is_symlink():
                continue
            if not (entry / ".git").exists():
                if entry.is_dir():
                    debris.append(str(entry))
                continue
            repos.append(entry)
        if clone_missing:
            want = gh_repo_names(acct)
            have = {e.name for e in acct_dir.iterdir() if (e / ".git").exists()}
            for name in sorted(want - have):
                missing.append(f"{acct}/{name}")
                if not dry_run:
                    subprocess.run(["git", "clone", "--quiet",
                                    f"git@github.com:{acct}/{name}.git",
                                    str(acct_dir / name)], capture_output=True)

    def probe(entry):
        # fetch 只更新远端引用、不碰工作区，dry-run 下同样执行
        if git(entry, "fetch", "--prune", "--quiet") is None:
            return {"path": entry, "state": "fetch-failed", "detail": ""}
        return inspect_repo(entry)

    with ThreadPoolExecutor(max_workers=12) as pool:
        rows = list(pool.map(probe, repos))

    for info in rows:
        if info["state"] == "behind" and not dry_run:
            if git(info["path"], "merge", "--ff-only", "@{upstream}") is not None:
                info["state"] = "updated"
            else:
                info["state"] = "ff-failed"
    report(rows, debris, missing, dry_run)
    bad = [r for r in rows if r["state"] in ("dirty", "diverged", "ahead", "ff-failed", "broken")]
    return 1 if bad or debris else 0


def gh_repo_names(acct: str) -> set:
    p = subprocess.run(["gh", "repo", "list", acct, "--limit", "500",
                        "--json", "name", "--jq", ".[].name"],
                       capture_output=True, text=True)
    return set(p.stdout.split()) if p.returncode == 0 else set()


def report(rows, debris, missing, dry_run):
    from collections import Counter
    counts = Counter(r["state"] for r in rows)
    print(f"== 体检 {len(rows)} 仓: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    for r in rows:
        if r["state"] not in ("clean", "updated"):
            rel = r["path"].relative_to(r["path"].parent.parent)
            print(f"  {r['state']:<12} {rel} {r.get('detail', '')}")
    updated = [r for r in rows if r["state"] == "updated"]
    if updated:
        print(f"== 快进 {len(updated)} 仓: " + ", ".join(r["path"].name for r in updated))
    if debris:
        print("== 碎片（账号目录只放 git 仓库）:")
        for d in debris:
            print(f"  {d}")
    if missing:
        print(f"== 缺失克隆 {'(dry-run 未补)' if dry_run else '(已补)'}: " + ", ".join(missing))
    if dry_run:
        print("(dry-run：未做任何写入)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", default=str(Path.home() / "github"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--clone-missing", action="store_true")
    args = ap.parse_args()
    sys.exit(sync(Path(args.workspace), args.dry_run, args.clone_missing))


if __name__ == "__main__":
    main()
