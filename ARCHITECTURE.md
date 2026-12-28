# 架构决策记录（ADR）：账号与仓库分层

> 状态：生效中 · 最近修订 2026-12-27
> 本文件回答一个问题：**一个新仓库该放哪、什么时候该搬家、什么时候该归档。**

## 1. 切分轴

切分依据是**访客该得出什么结论**，不是语言、不是领域、也不是时间先后：

| 访客的问题 | 该看的地方 |
|---|---|
| 他会写系统代码吗 | `holtwood-systems` |
| 他扛得住真实评测和限时吗 | `holtwood-arena` |
| 这些代码是他自己写的吗 | `holtwood-forks`（明确排除） |
| 他以前做过什么 | `holtwood-projects` / `holtwood-genomics`（小型产品与历史主线） |
| 这个人是谁、入口在哪 | `holtwood`（Profile / 索引 / 个人产品） |

按"语言"或"领域"切会同时混进原创与二手代码，把作品集的可信度打薄；按"访客结论"切才让每一层都能被独立验证。**这是唯一需要守住的规则。**

## 2. 放置判据

只有四条，按顺序判断，命中即停：

1. **不是自己写的** → `holtwood-forks`。包括上游研读副本、带本地补丁的实验分支、汉化/移植的衍生作品。
2. **有官方评测、榜单、限时提交** → `holtwood-arena`。包括竞赛工作区、题解记录、判题台账、榜单监视。
3. **是仍在推进的原创系统工作** → `holtwood-systems`。
4. **其余**：属于个人身份/工具/站点/个人产品 → `holtwood`；小型产品、学习实验与已停止推进的应用或领域主线 → `holtwood-projects` / `holtwood-genomics`。（2026-12-21 修订：projects 实际是"小型产品与实验"而不仅是坟墓——webrtc 对照对等仓仍在演化；停止推进只是其中一类，不是准入条件）

判据之外的常见误判：
- "它很完整"不是放进 systems 的理由，**是否仍在推进**才是。
- "它很久了"不是放进归档的理由，**是否还有主线投入**才是。

## 3. 晋升规则（arena → systems）

竞赛产物默认留在 `holtwood-arena`，但满足以下**全部三条**时提升到 `holtwood-systems`：

1. 代码已脱离赛题脚手架，能在仓内独立构建与运行；
2. 有一条能在普通硬件上复现的验证路径（不需要评靶机）；
3. 赛期已结束，且不涉及赛期保密约束。

提升时应在新仓库说明来源赛事与赛题，并在 `holtwood-arena` 留下指向新仓库的说明；**不删除**竞赛工作区。

## 4. 补丁规则（forks）

`holtwood-forks` 允许存在本地补丁分支，但必须满足：

- 组织描述与 Profile 必须写明"允许本地补丁"，不得暗示全部是零改动镜像；
- 补丁分支**不计入作品集**，也不在简历语境中称为个人项目；
- 补丁存活超过两周、且有可复现结果或已向上游提 PR 的，按第 3 条评估是否提升到 `holtwood-systems`；
- 衍生作品（汉化、移植、二次修改）在仓库 README 顶部标注上游与改动范围。

## 5. 归档规则

满足任一即归档，并在描述开头写明 `Archived: superseded by X` 或 `归档：不再推进`：

- 能力已被同领域后继仓库覆盖（例：`bwa-rust` → `minibwa-rust`，旧组织名重复仓 → `portfolio`）；
- 领域主线**策展停止**——不再修文档、不再做依赖维护、不再回应（2026-12-21 修订：
  原表述"生信主线转入维护模式"易被误读为"进入维护模式即归档"。维护模式本身不是归档信号：
  仍在策展 README、修补依赖的主线保持活跃归档态以外；只有连策展也停止时才归档。
  已冻结多年的单仓反例：`hugo-blog` 自述 2022 年起停更，2026-12-21 归档）；
- 赛期与赛后整理均已结束。

**归档不删除。** 被接管的旧实现是"能力随时间收敛"的证据，删除等于抹掉判断过程。

## 6. 命名规则

- 组织一律 `holtwood-<域>`，全部小写连字符；不接受不带前缀的组织名（会读成社区项目，也会从命名空间里漏出去）。
- 仓库名 = **主体 + 可选类型后缀**，全小写；多词用连字符，单 token 品牌名不加连字符（`bitcal`、`utop`、`wb2api`、`cudaimg`）。
- 类型后缀**允许且鼓励**，但必须一个词、能消歧。现行约定（由存量仓库归纳，不是臆造；示例只取公开仓）：

| 后缀 | 用在 | 现存例子 |
|---|---|---|
| `-index` | 结构化数据 + 生成视图的索引层 | `stars-index` `arena-index` |
| `-registry` | 权威登记 / 治理台账 | `repo-registry`（另有同名私有对照仓） |
| `-guide` / `-foundations` | 教学与学习主线 | `cpp-high-performance-guide` `cuda-foundations` |
| `-plan` / `-prep` / `-kit` | 计划、求职资料、工具集 | `ai-infra-serving-study-plan`（另有私有执行仓与私有工具集） |
| `-lab` | 实验体系 | 私有实验仓（名称不公开） |
| `-playbook` | 跨赛事方法论知识库：如何设计、如何验证、如何止损 | 私有方法库（名称不公开） |
| `-site` | 站点仓库 | `imshane-site` |
| `-server` | 与同名项目配套的服务端 | `cloud-bench` 配套服务端（私有） |
| `-minigame` | 微信小游戏（区别于小程序） | 个人小程序仓（私有） |
| `-rust` / `-zh_CN` 等 | 同一工具的第二实现 / 本地化变体 | `fq-compressor-rust` `minibwa-rust` |

- 竞赛仓库：`<赛事>-<年份>-<赛道>-<序号>-<题目slug>`（私有赛题仓完整实例见私有台账）。
- Fork 沿用上游名，不改（`vllm`、`Triton-Puzzles`、`Termius-Pro-zh_CN`）。
- 反面清单：不要把语言写进名字（`xxx-cpp`）；不要造无信息量的泛名（`my-project`、`tools`）；不要在一个功能域里混三种命名风格。
- 默认不为整齐而批量重命名；确需改名时必须同时处理 Pages 断链（同名跳转仓或自定义域名）并更新全部索引。

### 2026-11-19 改名决策：`repos-db` → `repo-registry`，`stars-db` → `stars-index`

`-db` 容易被读成数据库服务，实际两者都是「JSON 事实源 + 生成视图」。本次按显式决策更名：

- `repo-registry`：权威仓库登记与治理台账；另设同名私有对照仓承接不可公开的数据。
- `stars-index`：GitHub Star 收藏索引。

Pages 影响已处理：GitHub 只对仓库链接做 301，**project site URL 不会重定向**。因此旧仓名
`holtwood/repos-db`、`holtwood/stars-db` 保留为极小跳转仓，把
`holtwood.github.io/repos-db/`、`/stars-db/` 指向新站点；新地址为
`holtwood.github.io/repo-registry/`、`/stars-index/`。跳转仓不含业务数据，索引与数据只在新仓维护。

### 2026-12-21 整改决策：fork 归位、大小写与赛事前缀纠偏、归档落地

按第 2/5/6 条集中整改。涉及私有仓的确切名称按第 7 条不写入本文件，完整对照见
`holtwood-arena/arena-index` changelog 2026-12-21 篇与私有对照仓；本批均无 Pages 影响，
GitHub 自动保留旧名 301。

- **转移**：`holtwood/devinmonitor` → `holtwood-forks/devinmonitor`（公开 fork 归位第 1 条判据；
  本地 remote 规范为 origin=fork、upstream=上游）。
  `holtwood/lsix`（fork）因 2025-07 JetBrains DMCA 被 GitHub 封锁（HTTP 451），无法转移或修改，暂留置。
- **改名**（4 个私有仓，类别描述）：
  - 两个 GitCode 昇腾推理赛仓：脱离 `cann-2026-` 赛季前缀，改用 gitcode 赛事前缀并落实全小写
    （占用赛季前缀属家族归属错误）；
  - 一个 CANN 赛后研究仓：仅改全小写；
  - systems 一个历届赛题可复现学习仓：与 `<vendor>-llm-infra-lab` serving 实验体系消歧
    （该命名位留给 serving 实验体系，学习仓改用 `-repro` 类后缀）；
  - holtwood 一个 CANN 贡献运营仓：原名无信息量且 `cann-` 前缀易被读成 arena 家族，改含义明确的名。
- **归档落地**：`holtwood-genomics/bwa-rust`（公开；描述早已写 superseded by minibwa-rust，补打标记）；
  另有两个私有赛事仓复盘与终局 manifest 均已入库，归档与 `arena.yaml` 组状态收敛。
- **本地镜像**：`cannjudge/`、`flagos/` 容器条款废止（见 §10）；`~/github/_archive/` 接收
  huawei-af tar.gz×3、版本化前工作区 `cann-race/`、改名前旧目录
  `huawei-autofocus-peak-search-pre-rename`（内含未提交的公众号系列草稿，
  内容已由内容工作区的对应系列承接）；删除两个验证纯净的冗余克隆（零未提交、零未推送）。

### 2026-12-23 转移决策：小型产品与自用工具归位 projects

10 个私有应用/工具仓由 `holtwood` 转入 `holtwood-projects`。这是归属与本地镜像归位，
不是可见性变化：仓库仍保持私有，确切对照只记入私有对照仓。公开索引只更新计数、
组织定位与迁移类别，不列举具体仓库名；本地目录与 `origin` 已按 §10 同步。

### 2026-12-27 视图决策：arena 取消 `groups/` 软链目录

`groups/` 曾是 `arena.yaml` 的文件系统物化视图，用软链接在本地表达
`program/season/layer/group/repo`。它与「账号目录只放 git 仓库」的规则冲突，需要专门例外；
同时只支持单一层级，路径深，且与 `INDEX.md` 的信息重复。自本决策起，arena 的真实仓库只做
平铺克隆，语义导航只由 `arena.yaml`、`INDEX.md` 与 `arena.py list/tree` 提供；不再在账号目录
生成或保留 `groups/`。

## 7. 可见性与索引

- 私有仓可见性分级登记（2026-12-22 修订）：组织仓的**名称与一行定位**可进公开登记表
  （portfolio「私有仓登记」表），确保无游离仓失管；**内容、内部状态、实验细节**不进公开文档，
  公开引用只进统计数字。身份敏感的个人仓（求职/执行材料类）维持名称不公开列举。
  原规则「名称与描述均不进公开文档」废止——毕业件机制（tptax 等）公开后实验线存在性
  已不再秘密，登记防漂移收益大于名称保密收益。
- 索引层只有 `repo-registry`（公开）与其私有对照仓维护仓库清单；其余页面是视图，冲突时以 `repo-registry` 为准。
- `holtwood-arena` 的私有赛事仓库以 `arena-index/arena.yaml` 为**唯一事实源**；私有对照仓
  只统计该账号的私有数量，不重复登记赛事仓。两处都出现时以 `arena.yaml` 为准。
- 公开文档中出现性能数字时，必须绑定硬件、提交与测量方式；无复现路径的数字标注为"未独立复现"。
- **有 Pages 站点的仓库必须填 homepage**，且指向当前组织名下的 URL。组织改名不会重定向项目站点，
  旧组织域名的链接会直接 404（2026-11 已修复 `open-infra-ai.github.io` 与 `open-genomics.github.io` 的历史死链）。
- 文档载体固定为 README / `docs/` / Pages；不启用 Wiki 与 Projects 作为文档源（保持默认或关闭即可）。
- 组织级默认社区健康文件（CONTRIBUTING / SECURITY / PR 模板）放该组织的 `.github` 仓，对该组织所有仓库生效，
  不必逐仓复制。许可证没有默认值，按仓添加；公开仓必须有，私有仓转公开前补齐。

## 8. 运维要求

索引的准确性依赖两个定时任务，二者都需要**用户级 PAT**（`GITHUB_TOKEN` 无法跨账号读取，也无法读取 Star Lists）：

| 仓库 | Secret | 用途 | 失效表现 |
|---|---|---|---|
| `holtwood/repo-registry` | `AUDIT_TOKEN` | 跨 6 个账号拉取仓库清单与 ahead/behind | 审计步骤报 `Bad credentials (HTTP 401)` |
| `holtwood/stars-index` | `STARS_TOKEN` | 读取 Star 与 Star Lists | `Fetch stars` 步骤报 `Bad credentials (HTTP 401)` |

**PAT 会过期，过期后索引静默变旧。** 轮换后须手动触发一次 workflow，确认徽章日期前进。

## 9. 未决事项

以下事项需要人工在网页端操作，脚本或 API 无法代为完成：

1. **`electronic` 组织不可管理**。`GET /orgs/electronic/teams` 返回 403，说明当前账号不是其 admin，因此无法删除或改描述。它不属于本架构，保持现状即可。

已完成：`AUDIT_TOKEN` 与 `STARS_TOKEN` 已轮换；`repo-registry` weekly audit 自 2026-11-19 起多次成功，`stars-index` Sync Stars 自 2026-11-20 起连续成功（2026-12-08 核验）。

已完成：`open-genomics` → `holtwood-genomics` 组织改名（2026-11-19）。本地目录、13 个仓库的 `origin`、Pages 域名引用与索引数据均已同步；旧项目站点不重定向，因此文档中的 `*.github.io` 必须使用新域名。

已收敛（勿重复讨论）：`repo-registry` / `stars-index` 保留原名（§6）；个人执行材料归私有仓、旧面试材料仓已归档；竞赛仓一律进 `holtwood-arena`。

## 10. 本地工作区

本地镜像与远端同构，路径固定为 `~/github/<账号>/<仓库名>`：

- 仓库改名或迁移后，**本地目录与 `origin` 必须同步改**，否则下次 `git pull` 会落到旧路径或旧组织。
- 允许在某个仓库内部放**嵌套工作副本**（例如 `muse-spark-open-kernel-challenge/serving/sglang`），
  但它的 `origin` 必须指向真实仓库；这类副本不计入镜像清单。
- 日常同步：先 `git fetch --prune`，再看 `HEAD..@{u}`；只允许 `--ff-only`，不做隐式合并。
- 出现 `ahead > 0` 且远端已重写历史时**不自动合并**：先比较双方独有提交，必要时把旧本地主线打成
  `archive/...` tag，再删除 backup 分支；不保留两套长期分叉的主线。
- 默认分支：**新建仓库用 `main`**；存量 32 个 `master` 不做批量改名（改名会打断 clone、badge 与 CI 引用，
  收益为零），fork 一律跟随上游分支名。
- **账号目录下只允许放 git 仓库**。非仓库材料统一进 `~/github/_inbox/<主题>/`，处理完再归档或删除；
  空占位目录不留（要有东西才建目录）。
- 例外（2026-12-07）：账号目录根的 `AGENTS.md`、`CLAUDE.md` 与 `.agents/skills/` 是 `arena.py link` 生成的软链入口，
  正文与技能源码在该组织的索引仓维护；在镜像根开启的代理会话由此读到组织规则与组织级 skill。
  它们不进版本库，删掉后重跑 `link` 即可重建。
- 赛季工作区形态（2026-12-27 修订）：CANN 2026 赛季结束后，`cannjudge/` 机级工作区与
  `flagos/` 分组容器已解散，赛季仓以**平铺克隆**为正式镜像形态；`arena.yaml` 不再登记
  `local_dir`。语义分组由 `arena.yaml`、`INDEX.md` 与 `arena.py list/tree` 承担，物理布局保持平铺，
  不生成 `groups/` 等语义目录。未来赛季若重建机级工作区，再按需恢复 `local_dir` 登记。
- 例外（2026-12-02）：`holtwood-systems/models/` 是 GGUF 模型共享目录（不入库），
  各仓 README 以 `../models/` 相对路径引用；`holtwood-genomics/minibwa` 是
  minibwa-rust pin 住的 C 参考副本（无 origin，故意不建仓）。
- 备份与迁移遗物统一进 `~/github/_archive/`（2026-12-02 起），不散落账号目录。
- 未版本控制的工作区属于**风险项**：2026-11 发现 `holtwood-arena/amd`（AMD AI League，160 MB、
  34 个源文件）从未 `git init`，已建为同名私有仓。新工作区应第一天就建仓。
- **归档仓库仍需修文档时**（如组织改名导致的死链）：临时 `archived=false` → 推送 → 立即恢复
  `archived=true`；若分支保护要求状态检查，则走分支 + PR，不直接改默认分支。
