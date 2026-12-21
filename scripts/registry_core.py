"""registry 生成器共享核心：AUTO 占位符替换、markdown 表格与 CHANGELOG 维护。

repo-registry（公开）与 repo-registry-private（私有）共用本模块：
- 本仓是唯一真源；私有仓 vendored 副本必须与本文件逐字节一致，
  漂移由私有仓 test_generate.py 比对本地镜像强制发现（见私有仓测试）。
- 只放与数据模型无关的通用机制；各仓的数据加载与渲染配置留在各自 generate.py。
"""
import json
import re
import sys
from pathlib import Path

# AUTO 占位符对：<!-- AUTO:start <slug> --> ... <!-- AUTO:end <slug> -->
PLACEHOLDER_RE = re.compile(
    r"<!-- AUTO:start (\S+) -->.*?<!-- AUTO:end \1 -->", re.DOTALL)


def load_json(path):
    """读取 JSON 数据文件（UTF-8）。"""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dash(v):
    """表格单元格取值：空值渲染为 '-'，非字符串（如整数）转字符串。"""
    return "-" if v in (None, "") else str(v)


def replace_in_text(text, slug, block):
    """在内存文本中替换 slug 占位符之间的内容；缺失占位符则报错退出。

    只替换与 slug 同名的占位符对；文件中其他占位符对原样保留。
    """
    marker = f"<!-- AUTO:start {slug} -->"
    if marker not in text or f"<!-- AUTO:end {slug} -->" not in text:
        print(f"ERROR: 缺少占位符 {slug}", file=sys.stderr)
        sys.exit(1)

    def _repl(m):
        if m.group(1) != slug:
            return m.group(0)
        return f"{marker}\n{block}\n<!-- AUTO:end {slug} -->"

    new, n = PLACEHOLDER_RE.subn(_repl, text)
    if n == 0:
        print(f"ERROR: 占位符 {slug} 未匹配", file=sys.stderr)
        sys.exit(1)
    return new


def replace_placeholders(path, slug, block):
    """从磁盘读文件并替换 slug 占位符（供测试/单文件使用）。"""
    return replace_in_text(Path(path).read_text(encoding="utf-8"), slug, block)


def append_changelog(changelog_path, message):
    """向 CHANGELOG [Unreleased] 的 '### Changed' 段首插入一条目。"""
    changelog_path = Path(changelog_path)
    text = changelog_path.read_text(encoding="utf-8")
    anchor = "### Changed\n"
    idx = text.find(anchor)
    if idx == -1:
        print(f"ERROR: CHANGELOG 缺少 '{anchor.strip()}' 段落", file=sys.stderr)
        sys.exit(1)
    insert_at = idx + len(anchor)
    new = text[:insert_at] + f"- {message}\n" + text[insert_at:]
    changelog_path.write_text(new, encoding="utf-8")
