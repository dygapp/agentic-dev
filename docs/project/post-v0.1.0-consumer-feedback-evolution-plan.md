---
id: project:post-v0.1.0-consumer-feedback-evolution-plan
type: project
status: active
---

# v0.1.0 后 Consumer 反馈演进计划

## 1. 目的

把 `agentic-dev-v0.1.0` 之后仍有效的 Consumer 反馈收敛为**小粒度、顺序执行、逐项闭环**的演进事项，避免多个问题在同一上下文中一起分析，重新形成过长上下文和过度设计。

本文件只拥有演进事项、顺序、边界和统一闭环协议；Issue / Research 提供 Evidence，Skill / Guide / governance 继续拥有各自正式语义。

## 2. 基线与约束

本计划的发布起点：

- Release：`agentic-dev-v0.1.0`
- Integration commit：`ae8ee8032e34c046d619c719dad408edda2d2d8a`
- `skills/**` 是唯一正式 Consumer runtime product；
- Guides 只做按需 Bootstrap、方法理解和导航；
- Consumer 拥有项目事实、架构、current work、技术政策、授权和本地约束；
- 不恢复 Method selector、Rule Discovery、Capability Runtime、custom Release Builder、批量模型 grader 或多级 Gate。

旧 Issue 须在 `v0.1.0` 产品边界下重新解释，旧架构中的候选方案不自动进入当前设计。每个后续事项的执行基线则是开始该事项时最新已集成的 Repository Authority 与精确 HEAD；不得回退到发布起点而忽略此前已完成事项的变化。

## 3. 单项执行协议

一次只推进一个演进事项。当前事项收口前，不展开下一事项的详细分析或实现。

单项的讨论、方案草稿、交叉评审、运行日志与过程 Evidence 可以由对应 GitHub Issue / PR / Actions 暂存；**最终有效的权威结论与有长期恢复价值的关键取舍依据必须在集成前进入 Git 版本化的真实 owner**（Skill、Architecture、Guide、Project 或适用的其他资产），不能让 Issue / PR 成为唯一保存位置。`docs/project/**` 只保留仍具有稳定消费者的长期 Project Authority、Roadmap、阶段级演进协议、稳定演进摘要和必要 locator，不为每个事项复制全量实施记录。

每个事项统一执行：

1. **证据重新分析**
   - 固定当前精确基线；
   - 读取该事项对应的 Issue / Consumer Evidence；
   - 读取当前真正受影响的 Skill / Guide / governance；
   - 区分：已被当前模型消除、仍存在、Consumer-local、未验证。
2. **必要外部研究**
   - 只研究 Repository / Consumer Evidence 无法回答的具体技术事实；
   - 无必要则显式跳过，不建立大而全研究阶段。
3. **方案收敛**
   - 明确真正的语义 owner、修改范围、Consumer-local 边界、非目标、验收条件与负向约束；
   - 先判断是否无需 Provider 修改，再判断 Guide / 现有 Skill 调整，最后才考虑新增长期能力。
4. **实施**
   - 只实现冻结范围；
   - 不为后续事项预埋 Framework、registry、metadata 或 orchestration。
5. **聚焦验证与必要复核**
   - deterministic test / bounded fixture 优先；
   - 只有当前声明需要时才使用真实 Consumer 或 Runtime Under Test；
   - 高影响 Authority / canonical Skill contract / governance 变化才进入 Fresh / Independent Review。
6. **收口**
   - 在 Git 版本化的真实 owner 中回写最终决定、必要的关键取舍依据和适用边界，再将 Issue / PR 留作过程 Evidence；
   - 验证不读取 Issue / PR 讨论正文时，Fresh Context 仍能恢复当前需要的长期设计真值；
   - 更新本计划 / Roadmap / 对应 Issue；
   - 重新读取最新 baseline，再决定下一个事项是否仍成立。

Issue 中已有判断和候选方案只作为 Evidence。每个事项都必须优先问：

> 当前能力是否已经解决？是否只是 Guide / trigger / input contract 缺口？是否应留在 Consumer-local？是否真的存在稳定、跨 Consumer、可独立触发的新 procedure？

## 4. 后续演进事项

前置状态收口已经完成：Issue #172 已按 `v0.1.0` 当前产品模型明确 superseded / completed 并关闭；旧 Gate H / custom Release 路线不再是 Current responsibility。

### 演进事项 1 — Skill 与项目权威的适配边界

**来源**：Issue #58 最新 Design Authority feedback。

**问题**：重新判断 Agent 在使用现有 Skill 完成软件开发责任时，面对 Consumer 新增的合法 Current Authority，是否能够从当前 Repository 按需解析、消费、跨 Fresh Context 恢复、验证并把长期语义返回真实 owner；同时保持 Authority 与 Consumer-local Constraint 的语义边界。

**分析范围**：

- 当前 Skill 对项目权威的输入、使用和反馈回写边界；
- Guide 是否提供了足够的方法导航；
- Consumer-local Authority 是否已经足以解决问题；
- Agent / Skill / Guide / Authority / Constraint / Execution Unit 的主体与责任关系；
- Authority 在 planning / slicing / readiness / execution / debug / convergence / review 中的生命周期；
- 新的项目权威类型是否暴露真正的 Provider 通用缺口。

**非目标**：预设 Design 专用 Skill、通用 Authority registry，或把 Consumer 的 `DESIGN.md` 格式提升为 Provider 标准。

**完成 Evidence**：GitHub Issue #183 / PR #184。详细方案、实现前交叉评审、实施 Evidence 与最终 Fresh / Independent Review 由 GitHub 历史保存；长期稳定结论已回写真实 Architecture / Guide / Skill owner。

演进事项 1 已完成并集成。最终 exact candidate `9335ea22dea972e3b52fee160703d603708b583d` 的 Fresh / Independent Review 结果为 `Blocking=0`、`Medium=0`、`Low=0`、`FINAL REVIEW PASS`；随后通过 PR #184 集成，integration commit 为 `1cf3901d1096ca998a16923363c29f663bc8e1a2`。Focused validation 覆盖 deterministic repository contracts、Provider-unknown Authority bounded scenarios 与真实 Consumer `jilinjobs-cms` 的只读 applicability challenge；真实 Consumer adoption / runtime PASS 仍保持未验证。

### 演进事项 2 — 小规模变更的执行粒度

**来源**：Issue #179。

**完成 Evidence**：Issue #179 / PR #185；最终 candidate `0b346d478b2e49d591a0f2f429f82e9a671715b2` 通过 11/11 deterministic repository contracts 与 Fresh / Independent Review（`Blocking=0`、`Medium=0`、`Low=0`；[只读复核记录](https://github.com/dygapp/agentic-dev/pull/185#issuecomment-5855895673)）。CI Run #17 检出 PR merge ref `5904b00194669a64afdda7cba13cd40ff9f99854`，与 candidate 无文件差异并通过；随后集成于 `765ed1e48c4840402cfe13e8ce5c60cd342c020c`。

本事项把执行粒度与 branch / commit / CI / PR 集成政策分开：目标和验收可从当前 Consumer Authority 恢复、修改局部低风险可逆且无需独立执行生命周期时，Agent 可直接实施有界变更并按范围验证；正式 Execution Unit 留给需要独立恢复、协调依赖或独立验收的责任。`converge` 支持无正式 Unit 的完整变更判断。持续工作区中的未提交差异与本地验证是当前执行态证据，长期事实仍进入可恢复的 Repository / GitHub 状态；集成政策由 Consumer 自己决定。

没有新增 Direct Change / Work Batch artifact、Skill、WebCodex 专用 Method 或 GitHub transport Framework。真实 Consumer adoption / runtime PASS 尚未验证。

### 演进事项 3 — 多仓库项目的工作区与权威边界

**来源**：Issue #181。

**完成 Evidence**：Issue #181 / PR #186；最终 candidate `1f4e2b1a8b8f434265f5048b7f7d9e341c22b15f` 通过 12/12 deterministic repository contracts、嵌套 Git 隔离样例与 Fresh / Independent Review（`Blocking=0`、`Medium=0`、`Low=0`；[只读复核记录](https://github.com/dygapp/agentic-dev/pull/186#issuecomment-5856587052)）。CI Run #21 检出与 candidate 无文件差异的 PR merge ref `deaa137ed8abf40723b9a98c86f6c96e66603557` 并通过；PR #186 集成于 `b9ebbecf485192532071a4b25c1894ce18f327f6`。

本事项将 Project Repository + nested independent Component Repositories 确认为**推荐但非必选**的多仓库布局。项目级与组件级事实各有 Consumer-owned owner，跨仓 Fresh Context、Git 状态和授权逐仓恢复；父仓忽略组件目录不等于跟踪组件版本或免除 gitlink / 强制清理风险。跨仓集成、可重建候选或发布声明才需要明确项目与参与组件的精确身份 / SHA 组合，普通单仓变更不强制维护全量 baseline。长期方法导航在 [多仓库软件项目 Guide](../guides/multi-repository-projects.md)，没有新增 Skill、固定 `repositories.yaml` schema、bootstrap orchestrator 或 central registry。真实 Consumer adoption、跨宿主 instruction / Skill 发现及实际跨仓 CI 重建仍未验证。

### 演进事项 4 — 自动化验证路径与本地 Docker 资源生命周期

**来源**：Issue #180。

**问题**：为 AI 开发提供两条相互对应、可独立选择的自动化验证向导：GitHub Actions 路径与无需 GitHub 的本地 Docker 路径。本地路径能够承担 Consumer 选定的 CI 验证，并在持久 Runner 中按真实组件输入复用当前有效镜像与数据库基线、清理被替代版本和临时资源、约束 BuildKit cache，兼顾下一轮局部验证速度与磁盘占用。

排在演进事项 3 之后，避免提前假设 project / component identity。

重新分析先区分：

- 现有 `github-agent-workflow` 平台导航、`github-actions-verification` 可执行契约与新增 Actions 验证 Guide 的职责；
- 本地 Docker 作为独立验证路径所需的目标身份、可重复入口、证据和失败处理，不把 Actions Run 当作前提；
- 与 Docker 无关的通用 resource lifecycle invariant；
- Docker / BuildKit / GHCR / WSL specialization；
- 已由 `external-operation` / `github-actions-verification` 覆盖的责任；
- Consumer-local 实现政策。

本事项优先以两份按需 Guide 承载对应路径，保持 `execute-unit` / `converge` 的通用验证责任与 `github-actions-verification` 的 Actions 专项责任，不预设新增 Docker Skill、Provider 编排器或 Consumer 固定命令格式。发布镜像与生产部署不进入本事项；只有新的 Evidence 证明现有 Guide / Skill / Consumer-local 机制不足且存在稳定跨 Consumer procedure 时，才重新评估 Provider 能力。

Provider 文档层的结果由 [GitHub Actions 自动化验证 Guide](../guides/github-actions-automated-verification.md)和[本地 Docker 自动化验证 Guide](../guides/docker-automated-verification.md)承载。Issue #180 中的固定命令接口、统一缓存 schema 与真实持久 Consumer Runner 实测仍是原始候选及未验证边界，不因 Guide 建立而被宣称完成；真实采纳和磁盘收益须由具体 Consumer 后续证据证明。

### 演进事项 5 — Git Commit 生命周期与集成历史收敛

**来源**：Issue #188；真实 Consumer `dygapp/jilinjobs-cms` 的 EU-68 与历史 EU 暴露出 Readiness、CI / 测试、debug / Review 修复等执行步骤被机械转换成永久 commit 的问题。

本事项将 commit boundary 与 Method / Gate / Evidence 生命周期解耦：实现、验证与同一逻辑目的内的修复默认属于 Working State；只有 exact-Head Evidence、durable handoff 或其他可恢复 subject 需要时才形成 Candidate Commit；进入集成前通过 History Convergence 清理仅代表过程状态的 WIP / Readiness / Gate / iterative-fix commits，同时保留真正独立、可理解、可验证和可回退的多个 logical commits。因此不建立 `1 EU = 1 commit` 规则。

多仓场景按 Repository 独立收敛：Project Repository 与每个 Component Repository 分别拥有 history、授权和 candidate，父仓不能统一改写被忽略组件仓；需要精确组合时逐仓记录最终 identity / SHA。Git submodule 的 `160000` gitlink 是显式版本绑定，组件 SHA 改写后父仓 gitlink 与相关 Evidence 必须同步更新。没有新增 Commit Skill、中央 orchestrator、固定 baseline schema 或 Gate Framework。

**完成 Evidence**：implementation candidate `e21f207ebdcfa7bccccbf02079e28eff1f986db4`；14 / 14 deterministic repository contracts PASS；Fresh / Independent Review `Blocking=0`、`Medium=0`；`v0.2.0 → v0.2.1` release smoke 保持 15 个 Skill、只替换 `execute-unit` / `converge`、Consumer-owned 文件不变。正式发布身份由 `agentic-dev-v0.2.1` immutable tag 持有。

### 演进事项 6 — 长期设计知识的权威固化与收敛

**来源**：Issue #189，结合 `lotus-pki` 的组件化设计和 `jilinjobs-cms` 的技术替换代表性场景。

**问题与收敛方向**：在既有开放 Current Authority 的消费与回写能力之上，补齐「长期 Design 候选形成 → 合法 owner 建立/更新 → 发现与适用版本 → 执行中回流 → Design / Code / Contract / Tests convergence」的责任闭环；一个 EU 产生的稳定设计也可能具有长期约束价值。不能依赖永久 EU / 旧 Technical Plan 取代设计知识。

**边界**：依最少产品变更原则扩展现有 Skills，不新增独立 `detailed-design` Skill、固定 Design 目录、Registry 或全面事前设计。Technical Plan 是条件性施工方案；长期设计结论与必要取舍由版本化 Skill Architecture / Skills 持有，Issue / PR 仅作过程 Evidence。只有 Consumer 现有 owner 无法满足长期恢复、且独立记录确有稳定消费者时才考虑 ADR，并遵守其本地约定。独立任务平台、`work/` 和 EU 归档另议。

**验收重点**：单 EU 稳定接口、跨 EU 已有设计不额外规划、执行中新增长期设计、技术实现替换保留上层契约；以及局部小修不增产物、无 owner 必须升级、设计 / 实现漂移不得 READY、旧 owner 退役后的 current locator 迁移等正反例。实施与验证 Evidence 保存于 Issue #189 及后续 PR，稳定语义进入实际 canonical Skills / Guide，不为本事项创建第二套长期规范。

### 演进事项 7 — 长期知识健康治理与公共能力架构演进

**来源**：Issue #191；存量项目知识治理、同级知识细化失衡、公共能力抽象与 T23 型收敛问题，以及需求阶段主动识别/人工确认公共能力的补充反馈。

**Provider 收口**：Issue #191 / PR #201 已完成范围 A/B 与 7-C 独立复核及集成，正式分发身份为 `agentic-dev-v0.4.0` exact tag。长期有效语义进入 Skill / Architecture / Guide；[本轮历史计划](knowledge-health-and-architecture-evolution-plan.md) 退出活动职责。7-D Lotus PKI 升级和真实应用反馈另行授权，不把安装或 Provider PASS 外推为真实应用验证 PASS。

### 演进事项 8 — 增量构建、环境复用与最小必要验证

**来源**：Issue #203；Lotus PKI 在 Core 0.2.1 与 CA 消费演进中的重复构建、环境准备、依赖缓存复制、初始化和组合验证反馈。Consumer 项目仓本地提交 `6c9368e` 已形成构建环境治理及测试策略；这些具体政策仍由 Consumer 持有。基线为 `6f89379a44137c64112236c56c6dc5b9f6c140cb`（v0.4.0）。

**实施范围**：在 `slice-work`、`execute-unit`、`converge` 中分别补齐影响边界与验证安排、增量执行与有效复用、剩余组合验证；在 Docker Guide 解释资源生命周期与耗时比较，并同步局部直接变更的按需导航。现有最小充分验证与证据复用原则保持有效。仅修改 Guide 无法覆盖不读取 Provider 文档的普通 Skill 执行，因此将通用责任补入现有 Skill；具体资源和实现仍由 Consumer 自主选择。仅修改真实语义 owner，不新增 Skill、任务分级、强制阶段、通用缓存协议或编排器。无需外部研究；当前契约与 Consumer-local 政策足以判断通用指导缺口。

**发行规划**：负责人确认本事项按补丁版本演进，目标为 `agentic-dev-v0.4.1`。本次完善既有执行策略，不新增 Skill、职责、流程或不兼容的接入契约，因此不升级至 v0.5.0；Issue #202 不纳入本次发行。若独立复核发现实际不兼容变化，先返回范围与版本决策，不静默扩大发行内容。正式发布须在独立复核、获授权的集成及适用发行验证通过后进行；核对最终集成提交、CI 终态、标准 Skills 安装 / 升级（从 v0.4.0 到最终候选、15 项 inventory / lock、Consumer 自有文件保全）及远端 immutable tag 的实际绑定。安装升级验证不等于真实 Consumer 应用收益；Lotus PKI 升级和耗时观察另行授权，不作为本次 Provider 发行前置。

**验收与推进**：先固定上述范围，再实施；核对局部变更不触发无关全量工作、接口或质量契约变化及不明影响触发必要回归、缓存及配置失效不被误复用、测试状态隔离与真实初始化/迁移/发行义务保持、Unit 自身完成义务不被推迟、必要组合验证可集中且不漏验。执行现有 deterministic repository contracts 与聚焦契约检查，固定候选后按现行治理进行 Fresh / Independent Review，再决定集成。未取得原始耗时测量，不把文本契约检查外推为实际效率收益或 Consumer adoption PASS。

### 演进事项 9 — 基于实际变更的长期知识与实现一致性收敛

**来源与基线**：Issue #205，Lotus PKI Core 0.2.1 / CA 0.1.0 发行后项目级评审。基线为 `agentic-dev-v0.4.1`（`bf67de014489be3300886dbd8b79d7bab4995c05`）。Consumer 已提供长期设计与实际 Schema / 接口、直接消费者、长期验证入口及状态表达的差异证据；其中浏览器运行和旧集成脚本执行尚未复现，不将静态差异外推为运行失败。现有 Skills 已有长期回流和一致性责任，不能仅凭这些事实判定全部根因是 Skill 不足。

**范围与取舍**：以 `converge` 为主要执行 owner，从最终实际差异反向发现实际受影响但未列入计划或未修改的长期 owner、消费者和验证入口，双向核对设计与实现，区分冲突责任，限定完成声明。同步对齐 `review-change` 的独立挑战和知识健康 Guide 的收口/维护导航。现有 `execute-unit` 已要求长期设计回流、真实依赖和当前验证，不重复规定；不新增 Skill、工件、固定阶段、任务等级、全库扫描或常驻治理机制。Consumer 仍持有本地政策、合法知识载体、独立发行条件、权限与验收。仅凭原计划完成、链接有效或专项验证通过不能推导全部实际影响已经收敛。保留 v0.4.1 最小必要验证及局部直接执行路径。

**发行与验收**：负责人确认目标为补丁版本 `agentic-dev-v0.4.2`，仅处理 #205，不重开事项 6～8，不合并 #202。直接采用已提交事实，不重复 Consumer 复现、基线模型实验、构建或环境准备；无需外部研究。检查修订后契约能明确处理实际影响发现、双向一致性、持续验证入口及组件/项目声明边界。重点挑战原证据之外的局部变更、单仓、非 Markdown 权威载体、不可访问下游、获准设计与实现冲突、证据复用等边界；优先语义复核，存在实质不确定性才追加有界验证。执行现有 deterministic contracts；冻结 exact candidate 后 Fresh / Independent Review，按授权完成集成、适用的标准安装升级及 CI、正式 tag 绑定验证。不得把静态契约或安装证据外推为真实 Consumer 行为改善。#202 另行评估，发行版本待其实际变化性质确定。

### 演进事项 10 — 人工发起的存量项目综合评审

Issue #206 在 `agentic-dev-v0.4.2` 基线上评估无待合并变更、无可信上次基线时的独立重建与存量检查。用同一脱敏项目对照原指南、增强指南和独立候选，覆盖五类前台问题、后台恢复、负对照、复查和普通任务退出。首轮比较已提供方法材料，未覆盖用户启动成本。按负责人反馈补充短请求验证，要求只依赖已安装能力和项目自身事实，无需外部研究。[对照记录](../research/project-review-comparison.md)保留方法与限制，[准入决定](../architecture/skill-architecture.md#8-准入)和[按需入口](../guides/document-governance.md#人工发起项目综合评审)分别由架构和指南持有。新增 `review-project`，其余 15 个 Skill、普通开发流程和项目自身整改权限不变。

## 5. 默认顺序

```text
演进事项 1 — Skill 与项目权威的适配边界
→ 演进事项 2 — 小规模变更的执行粒度
→ 演进事项 3 — 多仓库项目的工作区与权威边界
→ 演进事项 4 — 自动化验证路径与本地 Docker 资源生命周期
→ 演进事项 5 — Git Commit 生命周期与集成历史收敛
→ 演进事项 6 — 长期设计知识的权威固化与收敛
→ 演进事项 7 — 长期知识健康治理与公共能力架构演进
→ 演进事项 8 — 增量构建、环境复用与最小必要验证
→ 演进事项 9 — 基于实际变更的长期知识与实现一致性收敛
→ 演进事项 10 — 人工发起的存量项目综合评审
```

顺序只表达当前规划：

- 先处理 Skill 与项目权威的适配边界；
- 再收敛小规模变更的执行粒度；
- 再澄清多仓库项目的工作区与权威边界；
- 再评估依赖项目 / 组件身份的本地 Docker 验证与资源治理，并与 GitHub Actions 路径建立对应导航；
- 随后的真实 Consumer commit-history Evidence 再启动事项 5，不把它预设为事项 4 的派生步骤。
- 设计详情权威固化的真实 Consumer 反馈再启动事项 6；不从事项 5 的 Git 生命周期反推设计知识的 owner。
- 事项 7 来自独立的真实 Consumer 维护和开发反馈，在事项 6 已形成的长期设计知识生命周期上补齐主动健康评审、知识细化与公共能力持续演进；不把它变成普通任务的强制流程。

事项 8 基于新的工程执行反馈，补齐事项 4 的资源复用导航与普通 Skill 执行之间的缺口，不重新打开事项 7 的 Provider 范围。

每个事项收口后都可以基于新 Evidence 调整、拆分或删除后续事项。

## 6. 当前停止点

演进事项 1～3 已按各自 Issue / PR / Git Evidence 集成。事项 4 基于 Issue #180 收敛为 GitHub Actions 与本地 Docker 两条按需验证 Guide。事项 5 基于 Issue #188 收敛 Working State、Candidate Commit 与 History Convergence，并同时覆盖单仓、嵌套独立仓与 submodule；本次 runtime delta 通过 `agentic-dev-v0.2.1` 发布。

演进事项 6 的设计知识责任与关键取舍由当前 Git 版本化的 Architecture / Skills / Guide 承担，相关过程证据在 Issue #189 / PR #190；具体集成、发布身份仍以实际 Git / GitHub 为准。**本项的 Provider 契约验证不等于真实 Consumer adoption 或 Runtime PASS**。多轮 Docker 构建的磁盘占用与回收、不同宿主的运行差异，以及任何发布环境用途同样不属于已验证的 Provider 成果；后续新的稳定跨 Consumer 缺口仍须另行确认 owner、边界和验收。

事项 7 的 Provider 范围已收口，正式发布事实以实际 Git tag 为准。Lotus PKI 项目仓 `AGENTS.md` 已声明采用 v0.4.0；真实应用观察继续由 Consumer 负责。事项 8（Issue #203）已发布 `agentic-dev-v0.4.1`，远端标签绑定 `bf67de014489be3300886dbd8b79d7bab4995c05`，Provider 范围收口。事项 9（Issue #205）已完成 Provider 契约收敛、独立语义复核、17/17 deterministic contracts 与有界标准安装升级验证；正式发行身份以 `agentic-dev-v0.4.2` 的实际远端标签绑定和发行 CI 为准。真实 Consumer 行为改善尚未验证。Issue #202 不纳入本事项。

事项 10 已完成有界对照，采用独立 `review-project`，指南只保留导航。版本标识为 `agentic-dev-v0.5.0`，正式发行以远端标签绑定及 CI 为准。未评估实际替换交付或长期收益。后续事项另行判断。
