# Changelog

本文件遵循 [Keep a Changelog](https://keepachangelog.com/) 格式。


## 2026-12-28

### Changed
- 同步 CANNJudge/CANN 2026 公开赛题目录：十月天梯赛补齐 7 题、精确赛期与题面页，补登各题 `problem_id` 与难度；挑战赛状态改为「已收官」，评测环境精确为 Ascend 910B2。公开仓仍不收录私有解题仓库名、路径或内容。

## 2026-12-27

### Changed
- ADR 视图决策：`holtwood-arena` 取消 `groups/` 软链目录；真实仓库保持平铺克隆，语义导航改由 `arena.yaml`、`INDEX.md` 与 `arena.py list/tree` 承担。账号目录「只放 git 仓库」的 `groups/` 例外废止。
- `scripts/sync_workspace.py` 的账号目录白名单同步移除 `groups`，只保留 `.agents` 软链入口容器；补回归防止旧例外回流。

## 2026-12-24

### Added
- `holtwood-systems/parakit` 转公开后入册：轻量 C++20 并行脚手架（bounded pipeline、backpressure、ordered commit），定位为 P2 / HPC 辅助项目。

### Changed
- `holtwood-systems` 计数随 `parakit` 公开修正为 public 11 / private 4；仅做本条入册与计数修正，未执行全量 audit，避免混入无关 fork ahead/behind 漂移。

## 2026-12-23

### Changed
- 10 个私有应用/工具仓由 `holtwood` 转入 `holtwood-projects`；公开索引只登记迁移类别并同步计数（`holtwood` 私有 28 → 18、`holtwood-projects` 私有 1 → 11），确切对照留在私有对照仓。未执行全量 audit，避免混入无关 fork 漂移。
- `holtwood-projects` 组织定位由「历史应用与工具 · 维护模式」改述为「小型产品、应用与工具」，对齐 ADR 2026-12-21 判据与本次归位。

## 2026-12-22

### Changed
- ADR §7 可见性规则分级化：组织仓名称+一行定位可进公开登记表（对齐 portfolio 已落地的
  「私有仓登记」实践），内容与内部状态维持不公开；身份敏感个人仓维持不列名。
  原「名称与描述均不进公开文档」规则废止——毕业件机制使实验线存在性已公开，
  登记防漂移收益大于名称保密收益。
- tptax 入册 P1（PR #24）并补齐安全基线；chat-stash/bitcal 安全缺口闭合（PR #25），
  全舰队行动缺口清零。

## 2026-12-21

### Changed
- ADR 判据措辞对齐：projects 组织定性由「已停止推进」扩为「小型产品、学习实验与已停止推进」（对照学习对类仓仍在演化的事实归位）；一个已被取代的私有求职准备仓按 §5 补归档（描述早已写明取代关系，仅缺归档标记）。
- 归档规则细化：ADR §5 修订——维护模式本身不是归档信号，策展停止才是；`holtwood/hugo-blog`（自述 2022 年起停更）归档落地。
- 生成器共享核心抽取：`scripts/registry_core.py` 成为占位符替换/表格/CHANGELOG 机制的唯一真源，`generate.py` 改为薄装配；渲染输出逐字节不变（`--check` 与全量渲染零 diff 验证）。私有对照仓 vendor 本文件并由其测试比对漂移。
- 新增跨账号工作区同步工具 `scripts/sync_workspace.py`：对 6 个账号全部本地克隆并行 fetch、干净且仅落后的仓 `--ff-only`，报告脏仓/领先/分叉/碎片（arena 清单级同步仍由 arena.py 负责）；补 `test_sync_workspace.py` 与 CI 步骤。
- 许可补齐：`holtwood/repos-db`、`holtwood/stars-db` 与 3 个组织 `.github` 仓补 MIT LICENSE（ADR 公开仓许可要求清零）。
- 跨账号整改：公开 fork `devinmonitor` 从 holtwood 转移到 holtwood-forks（ADR 第 1 条判据归位）；4 个私有仓按 ADR 改名决策执行（赛事前缀纠偏、全小写、serving 实验体系命名位消歧），确切名称按第 7 条不写入本文件，对照见 ADR 2026-12-21 决策条与私有对照仓。
- 归档落地：`holtwood-genomics/bwa-rust` 补打归档标记（描述早已写明 superseded）；两个私有赛事仓与 arena.yaml 组状态收敛归档。
- ADR §10 修订：cannjudge/flagos 容器条款废止，赛季仓以平铺克隆为正式镜像形态；本地碎片迁入 `~/github/_archive/`。
- 运行审计刷新：devinmonitor 账号归属、fork ahead/behind 与账号统计；`audited_at` 更新为 2026-12-21。

## 2026-12-08

### Changed
- 对抗性审查后重构 branch protection 治理：新增共享策略层 `governance_policy.py`，enforcement 不再依赖旧 scorecard 缺口而是全量幂等收敛；scorecard 区分行动缺口与豁免风险接受，并将保护接口瞬时失败记为 error 而不是误判未保护。
- 修正 scorecard 分支保护判定：分支受保护不等于必须有 required status checks，基础保护也应计为已保护。
- 分支保护策略即代码落地：`data/branch-protection-policy.json` + `scripts/enforce_branch_protection.py`；31 个公开仓已启用保护，3 个严格仓带 required checks，8 个展示/遗产仓列入风险接受豁免。
- 新增公开仓安全治理 scorecard：每周在公开仓免费 Actions 中汇总 LICENSE、CI、Dependabot、secret scanning、push protection 与分支保护缺口；不消耗私有仓额度。
- 运行每周审计刷新 fork ahead/behind 与账号统计；`audited_at` 更新为 2026-12-08。
- 安全 baseline 批量启用：47 个公开、未归档、非 fork 仓已开启 Dependabot vulnerability alerts、automated security fixes、secret scanning 与 push protection。

- 说明：`holtwood/lsix` 因 DMCA 451 属于审计脚本登记的长期不可达条目，账号实时计数与主题收录条目数不应直接相等。

## [2026-12-08]

### Fixed
- 泛化历史 changelog 中两个不应公开的确切私有仓名；此修改只降低当前 HEAD 暴露面，不声称清除公开 Git 历史。
- 将 ADR 中内部组件的确切名称改为类别描述，并修正 PAT 仍失效的过期状态记录。
- 新增 push/PR 门禁：运行生成器测试并检查生成文件与磁盘一致。

## [2026-12-02]

### Changed
- 数据快照更新（2026-12-07）：登记 devinmonitor，纠正 tutorials 的瞬时不可达标记
- 数据快照更新（2026-12-07）：ahead/behind 与链接状态已刷新；四个公开仓的许可字段补为 MIT
- 本地工作区终态对齐 `~/github/<账号>/<仓库名>`：解散 `open-infra-ai/` 幻影并排工作区
  （9 个重复克隆无独有分支/未推送内容，随 `third_party/` 一并清除，释放约 34 GB；
  GGUF 模型文件迁 `holtwood-systems/models/` 保持各仓 `../models/` 复现命令有效，
  工作区治理 changelog 归档 `_archive/open-infra-ai-workspace/`）；`ai-infra-radar` 归位个人号目录。
- `race/`、`cannjudge/` 并入 `holtwood-arena/`：cannjudge 作为自含机级工作区整体迁移
  （lane 结构与 ec_tools 软链不变），flagos 保持 ADR §10 分组容器例外。
- 组织改名本地同步：`open-genomics` → `holtwood-genomics` 目录与 13 个 remote；
  一个个人号私有执行仓、`tensortonic-solutions`（arena）、`JadeAI`（forks）本地归位；
  本地目录名与仓库实名对齐（`ai-infra-serving-study-plan`、`repo-registry`、`stars-index`、
  本 registry 的私有对照仓、`chip-2026-task1-patientphex`、flagos 小写实名）。
- 分支：个人号 4 个私有仓与 cuda-foundations、cpp-high-performance-guide、bitcal 完成
  master→main（CI 分支触发同步修复，Pages 源与分支保护随迁）；**其余存量 master 遵照
  ARCHITECTURE §10 不批量改名，维持现状**。此为先前一次性小范围执行，不构成批量改名先例。
- `nano-vllm` 未入库的逻辑测试（567 行）抢救至 `holtwood-forks/nano-vllm` 的
  `add-logic-tests` 补丁分支，符合 forks 补丁规则。
- 备份归集 `~/github/_archive/`（bare 仓库、bundle、工作区档案），空壳目录清除；
  多机器漂移的 17 个本地克隆完成 ff-only 同步，全量镜像 ahead/behind 归零。

## [2026-11-19]

### Changed
- 治理：公开输出统一过滤非公开仓库（生成器 + 回归测试），公开数据移除 2 条私有仓记录；同步组织公开仓库计数
- 治理：移除公开文档中的私有赛事仓名称，并将 `groups/` 说明收口为三棵语义树。
- 治理：刷新私有学习项目迁移后的账号统计与审计数据
- 仓库由 `holtwood/repos-db` 更名为 `holtwood/repo-registry`，私有对照仓同步更名；
  Star 索引由 `holtwood/stars-db` 更名为 `holtwood/stars-index`。
- `ARCHITECTURE.md §6` 命名规则改为 `-registry` / `-index` 两类，并记录 Pages 断链处理方式：
  旧仓名保留为跳转仓，旧 project site URL 指向新站点。
- `README`、`index.html`、`methodology.md`、catalog、生成脚本与 `data/repos.json` 中的旧名已同步。

## [2026-11-06]

### Changed
- 数据快照更新（2026-11-19）：ahead/behind 与链接状态已刷新
- 2026-11-19 本地目录治理：未版本控制的 AMD 工作区建为私有仓，`_inbox` 暂存非仓库材料，清理 4 个空占位目录
- 2026-11-18 二次治理：ucup 迁入 arena 并登记分组；新增 chip/huawei 分组与 custom properties；修复 4 处指向已撤销组织域名的死链；补齐 homepage/topics；ARCHITECTURE 增加本地工作区与默认分支约定
- 2026-11-18 复核：chip-2026-task1-patientphex 迁入 arena，私有试点仓迁入 systems，个人执行材料归私有仓、旧面试材料仓归档；个人小程序私有仓完成改名（名称不公开列举）；索引刷新至 147 仓库
- 架构收敛（2026-11-09）：gpumode-vectorsum / tensortonic-solutions 迁入 holtwood-arena，Ascend 实验线迁入 holtwood-systems；私有仓库移出公开目录；账号统计改为由 total-public 推导；新增 ARCHITECTURE.md 决策记录
- 仓库导航按新组织架构重排：`holtwood`（个人主品牌）、`holtwood-systems`（AI Infra / HPC）、
  `holtwood-arena`（比赛与 benchmark）、`holtwood-forks`（上游研读）、`holtwood-projects`
  （历史应用）、`holtwood-genomics`（生信旧主线，维护模式）。
- `open-infra-ai` → `holtwood-systems`、`cannjudge` → `holtwood-arena` 的组织改名与仓库
  归属同步到账号统计、链接与迁移记录；旧组织根 404，仓库级旧地址仍靠 301。
- README 精选区改为当前主线优先，生信旧主线退出首屏；`holtwood-owned.md` 只列个人号
  原创仓库，迁入组织的 `cpp-high-performance-guide` 归入 `holtwood-systems` 组织表。
- 竞赛索引收口：CANN 2026 电力行业算子专场结束；十月天梯赛补 4 道公开题目页；
  2026 CANN 挑战赛西北赛区初赛归档。私有赛事工作区不因比赛结束公开，也不在文档中列举。

## [Unreleased] — 2026-11-03

### Fixed
- README 两处指向旧面试材料仓的失效公开链接：该仓已于 2026-10-25 迁回个人号并转私有，改为按私有仓泛化表述（职责边界表同步）。
- `JadeAI` 实为 `LingyiChen-AI/JadeAI` 的 fork，自 `holtwood-projects` 迁回 `holtwood-forks`，repos.json 同步修正 account/property/upstream。

### Added
- README 职责边界表新增 [holtwood/race](https://github.com/holtwood/race)：性能工程竞赛实验室（Speed Demon / 1BRC / PPC / DIMACS / AHC）。
- 数据快照更新（2026-11-03，audit.py）：补录 `race`（holtwood-owned / hpc-and-transferable）与 `cmdc-statusline`（holtwood-owned / tools-and-unrelated）；21 处字段刷新（ahead/behind、可见性、账号计数）。

## [Unreleased] — 2026-08-19

### Added
- 新增 `data/contests.json` + `catalog/competitions.md`：竞赛与赛题索引（比赛信息、
  公开题目页、`problem_id`、难度）。README 增加"竞赛与赛题"区块与徽章，侧边栏增加条目。
  只收录公开可访问信息，私有解题仓库名称与路径不进入本仓库。

### Changed
- 组织改名终稿落地：build-workbench→holtwood-projects、deep-dives→holtwood-forks、CANN-Judge→cannjudge；9 个个人号 fork 迁入 holtwood-forks，账号计数、链接与迁移记录同步
- 数据快照更新（2026-09-10）：ahead/behind 与链接状态已刷新
- 账号迁移:LessUp → holtwood(repos-db);README 主页化 + GitHub Pages 部署
- 新增 README 主要项目精选区(render_featured)与 GitHub Pages 文档站部署(pages.yml)

- 恢复本仓库作为**独立仓库导航中心**的职责：README 从"已合并跳转页"重写为导航首页，
  含账号概览、目录结构与职责边界表。
- 新增 `catalog/` 八个分类文件（lessup-owned / forks-and-translations / organizations /
  original-projects / ai-infra / hpc-and-transferable / tools-and-unrelated /
  retired-and-migrated），基于 2026-08-19 GitHub API 实时数据。
- Fork 目录记录 22 个 Fork 的上游、ahead/behind 快照与中文注释性质说明。
- 组织仓库全部通过 contributors 审计，确认个人主导的项目清单。
- 新增 `methodology.md` 记录审计方法与字段定义。

### Removed

- 删除被 `catalog/` 取代的旧扁平分类文件：ai-infra-core.md、ai-infra-auxiliary.md、
  hpc-and-systems.md、personal-projects.md、tools-and-others.md、repo-index.md、
  learning-path.md（与私有执行仓中同名文件逐字节相同，经 diff 验证；
  learning-path 属于学习计划，保留在私有执行仓）。

### Unchanged

- `deep-dives/`（21 个仓库深读笔记）保留在本仓库，作为唯一事实来源；
  私有执行仓中的相同副本已在彼处删除（见其 CHANGELOG）。
