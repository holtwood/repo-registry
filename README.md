# repo-registry

holtwood 名下 GitHub 仓库的权威地图：账号怎么分工、仓库归哪里、公开竞赛有哪些、旧仓库迁到了哪里，都以这里为准。

其他索引页——[portfolio](https://github.com/holtwood-systems/portfolio)、[arena-index](https://github.com/holtwood-arena/arena-index)、[holtwood-projects.github.io](https://holtwood-projects.github.io) 和各组织 Profile——都是按用途切出来的视图。与本文冲突时，以本文和 `data/repos.json` 为准。面向访客的精选入口是 [imshane.site/projects](https://imshane.site/projects)。

本仓由结构化数据和生成视图组成，不是数据库服务。Star 收藏索引在 [stars-index](https://github.com/holtwood/stars-index)；私有仓库另有私有对照台账。仓库在 2026-11-19 由 `repos-db` 更名为 `repo-registry`，旧 Pages 地址保留跳转页，背景见 [ARCHITECTURE.md §6](ARCHITECTURE.md)。

审计日期和总数以徽章为准；数据由 `scripts/audit.py` 刷新，口径见 [methodology.md](methodology.md)。

<!-- AUTO:start badges -->
![审计日期](https://img.shields.io/badge/审计-2026--12--22-4c9) ![仓库总数](https://img.shields.io/badge/仓库-172-4c9) ![公开](https://img.shields.io/badge/公开-95-blue) ![Fork](https://img.shields.io/badge/Fork-32-orange) ![竞赛](https://img.shields.io/badge/竞赛-3-blue) ![赛题](https://img.shields.io/badge/赛题-18-orange) ![文档站](https://img.shields.io/badge/文档站-docsify-8A2BE2)
<!-- AUTO:end badges -->

## 账号分工

| 层级 | 账号 / 组织 | 状态 | 职责 |
|------|-------------|------|------|
| 个人主品牌 | [holtwood](https://github.com/holtwood) | 活跃 | Profile、索引、开发环境、个人站点与个人产品 |
| 原创系统 | [holtwood-systems](https://github.com/holtwood-systems) | 活跃 | CUDA/Triton 算子、推理运行时、Serving 控制面与可复现证据 |
| 比赛与 benchmark | [holtwood-arena](https://github.com/holtwood-arena) | 活跃 | CANN / FlagOS / Kunpeng / Muse 工作区、题解记录与公开 `race` 实验室 |
| 上游研读 | [holtwood-forks](https://github.com/holtwood-forks) | 常驻 | 上游源码阅读副本与本地补丁分支；不主张原创，不计入作品集 |
| 小型产品与应用 | [holtwood-projects](https://github.com/holtwood-projects) | 活跃 | 小型产品、应用与工具项目；按产品独立维护 |
| 生信旧主线 | [holtwood-genomics](https://github.com/holtwood-genomics) | 归档维护 | 生物信息与 C++/Rust 系统软件，只做必要修复 |

归属、晋升、补丁、归档和命名规则见 [ARCHITECTURE.md](ARCHITECTURE.md)。

## 主要项目精选

<!-- AUTO:start featured -->
| 项目 | 语言 | 归属 | 定位 |
|---|---|---|---|
| [cuda-foundations](https://github.com/holtwood-systems/cuda-foundations) | C++ | holtwood-systems | CUDA 算子工程学习路径，SGEMM 到可复用推理组件（原 cuda-kernel-academy） |
| [cuflash](https://github.com/holtwood-systems/cuflash) | CUDA | holtwood-systems | 从零 CUDA C++ FlashAttention 前后向（FP16/BF16 WMMA），含 grid.y 越界修复与 causal 跳过优化 |
| [paged-serving](https://github.com/holtwood-systems/paged-serving) | Rust | holtwood-systems | PagedAttention 分页 KV + Continuous Batching 控制面（Rust）；3 并发 e2e 与 llama.cpp greedy 对齐（诚实记录量化差异） |
| [portfolio](https://github.com/holtwood-systems/portfolio) | Markdown | holtwood-systems | holtwood-systems 的系统作品集入口：CUDA/Triton、推理运行时、Serving 与证据导航 |
| [tiny-llm](https://github.com/holtwood-systems/tiny-llm) | C++ | holtwood-systems | CUDA 原生 C++ 推理引擎：GGUF 加载、W8A16 量化、分页 KV；性能数字以仓库当前报告为准 |
| [trifuse](https://github.com/holtwood-systems/trifuse) | Python | holtwood-systems | Triton 算子库（RMSNorm+RoPE/SwiGLU/FlashAttention/SGEMM）+ torch.library 注册 |
| [perf-race-lab](https://github.com/holtwood-arena/perf-race-lab) | Python | holtwood-arena | 性能工程竞赛实验室：Speed Demon / 1BRC / PPC / DIMACS / AHC；数字绑定硬件与证据 |
| [ai-infra-serving-study-plan](https://github.com/holtwood/ai-infra-serving-study-plan) | Markdown | holtwood | AI Infra（LLM serving）学习计划：kernel、vLLM/SGLang 内部与 mini serving engine |
| [cpp-high-performance-guide](https://github.com/holtwood-systems/cpp-high-performance-guide) | C++ | holtwood-systems | 可运行的 C++20 性能工程指南：示例、基准、VitePress 文档站 |
<!-- AUTO:end featured -->

按主题浏览见下方分类和 [文档站](https://holtwood.github.io/repo-registry/)。

## 竞赛与赛题

这里只收录公开可访问的信息：比赛名、公开题目页、`problem_id`、难度和评测环境。私有赛事工作区不在本仓列举。

<!-- AUTO:start competitions-index -->
| 比赛 | 平台 | 赛期 | 题数 | 状态 | 题面页 |
|---|---|---|---|---|---|
| 昇腾AI行业创新大赛——2026电力行业算子专场 | CANNJudge 昇腾算子判题平台 | 2026-09-20 ~ 2026-11-06 | 10 | 已结束 | [题目列表](https://cannjudge.cn/public/2026_electronic) |
| CANNJudge 2026 十月天梯赛 | CANNJudge 昇腾算子判题平台 | 2026-10-14 ~ 2026-11-30 | 7 | 已结束 | [题目列表](https://cannjudge.cn/public/ladder_october) |
| 2026 CANN 挑战赛西北赛区初赛 | CANN 挑战赛 | 2026 | 1 | 已收官 | - |
<!-- AUTO:end competitions-index -->

2026-11-06：CANN 2026 电力行业算子专场已结束；十月天梯赛已结束，早期 CANN 挑战赛已收官。逐题明细见 [catalog/competitions.md](catalog/competitions.md)。

## 文档站与主题索引

可搜索文档站：<https://holtwood.github.io/repo-registry/>

- [竞赛与赛题](catalog/competitions.md)
- [holtwood 个人原创与索引](catalog/holtwood-owned.md)
- [Fork 与上游研读](catalog/forks-and-translations.md)
- [holtwood-systems 组织概览](catalog/organizations.md)
- [原创系统与公开赛道](catalog/original-projects.md)
- [AI Infra 优先级与阅读范围](catalog/ai-infra.md)
- [HPC 与可迁移能力项目](catalog/hpc-and-transferable.md)
- [工具类与非 AI Infra 项目](catalog/tools-and-unrelated.md)
- [已撤销/已迁移仓库与失效链接](catalog/retired-and-migrated.md)

深读笔记在 [deep-dives/](deep-dives/)；审计方法在 [methodology.md](methodology.md)。

## 账号概览

<!-- AUTO:start accounts -->
| 账号 | 可见仓库 | 公开 | 私有 | Fork |
|------|---------|------|------|------|
| holtwood（个人身份 / 索引 / 私有实验） | 31 | 13 | 18 | 0 |
| holtwood-systems（AI Infra / HPC 系统） | 15 | 11 | 4 | 0 |
| holtwood-arena（比赛与 benchmark） | 46 | 6 | 40 | 0 |
| holtwood-forks（上游研读） | 33 | 33 | 0 | 32 |
| holtwood-projects（小型产品、应用与工具） | 34 | 23 | 11 | 0 |
| holtwood-genomics（生信旧主线 · 维护模式） | 13 | 9 | 4 | 0 |
<!-- AUTO:end accounts -->

账号概览是审计日的全量快照：私有仓库只计数量，不列名称。下方主题索引收录全部 Fork、当前主线、公开赛道和历史代表作，不追求逐仓穷举；未进入索引的公开仓库不代表不存在。`holtwood/lsix` 因 DMCA 下架（接口返回 451），不计入公开仓库计数，只在盘点中保留记录。

## 目录

```text
catalog/
  competitions.md           # 竞赛与赛题（仅公开信息）
  holtwood-owned.md         # holtwood 个人原创与索引
  forks-and-translations.md # Fork 记录：上游、ahead/behind、阅读建议
  organizations.md          # holtwood-systems 组织概览
  original-projects.md      # 原创系统与公开赛道
  ai-infra.md               # AI Infra 优先级与阅读范围
  hpc-and-transferable.md   # HPC 与可迁移能力项目
  tools-and-unrelated.md    # 工具类与非 AI Infra 项目
  retired-and-migrated.md   # 已删除/已迁移仓库与失效链接
deep-dives/                 # 上游仓库深读笔记
ARCHITECTURE.md             # 分层决策记录
methodology.md              # 审计方法与字段定义
CHANGELOG.md
```

## 怎么查

- 看原创系统：[catalog/original-projects.md](catalog/original-projects.md)
- 看某个 Fork 的架构和学习路径：[deep-dives/](deep-dives/)
- 按学习优先级排阅读顺序：[catalog/ai-infra.md](catalog/ai-infra.md)
- 看竞赛和赛题：[catalog/competitions.md](catalog/competitions.md)
- 查失效或迁移链接：[catalog/retired-and-migrated.md](catalog/retired-and-migrated.md)

## 与其他索引的关系

这些页面不各自维护一份仓库清单；条目归属以本仓的账号分工和 `data/repos.json` 为准。

| 仓库 | 职责 |
|------|------|
| repo-registry（本仓库） | 仓库盘点、分类、导航、迁移记录、deep-dives |
| [holtwood/holtwood](https://github.com/holtwood/holtwood) | 个人主页与对外入口 |
| [holtwood-systems/portfolio](https://github.com/holtwood-systems/portfolio) | 系统作品集、跨仓契约与证据索引 |
| [holtwood/ai-infra-serving-study-plan](https://github.com/holtwood/ai-infra-serving-study-plan) | 公开的 AI Infra / LLM Serving 学习计划 |
| [holtwood-arena/.github](https://github.com/holtwood-arena/.github) | 比赛与 benchmark 的公开入口 |
| [holtwood-forks/.github](https://github.com/holtwood-forks/.github) | 上游研读范围与边界说明 |
| [stars-index](https://github.com/holtwood/stars-index) | Star 资源分类索引 |

## 维护

```bash
python3 scripts/generate.py          # 重新渲染表格
python3 scripts/generate.py --check  # 校验生成结果与磁盘一致
python3 scripts/sync_workspace.py    # 跨账号本地镜像体检与快进同步（--dry-run 先看）
```

结构化字段由脚本刷新；分类、定位和迁移判断仍然需要人工维护。修改数据或模板后运行 `--check`。
