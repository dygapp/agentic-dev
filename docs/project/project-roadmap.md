---
id: project:roadmap
type: project
status: active
---

# 项目路线图

## 当前基线

本仓内容对应 `agentic-dev-v0.5.0`，正式发行身份以远端同名标签及对应提交的 CI 结果为准。上一版本 `agentic-dev-v0.4.2` 的标签绑定 `bd22fb52dfb7b334113266c43f60662c8570d62c`。极简 Provider 产品模型保持不变：

- `skills/**` 是唯一正式 Consumer-facing runtime product；
- `docs/guides/**` 只为人和 AI 提供按需 Bootstrap、方法理解与下一步导航；
- Consumer 自己拥有 Product / Requirement / Architecture / current work、技术政策、授权和本地约束；
- Provider ordinary bootstrap 只恢复 Repository Authority、Roadmap 与当前责任直接需要的少量治理 / 产品资产，不运行 Method selector、Project Capability Profile、Rule Discovery 或中央 Capability Runtime；
- Provider 自身只保留少量直接 governance，普通修改使用与声明匹配的最小 deterministic validation 与必要 Review，不恢复批量模型 grader、custom Release Builder 或多级 Gate；
- 历史复杂机制解决过的 bounded context、Consumer ownership、Evidence integrity、Fresh Context、human escalation 等长期语义已经进入 Skills、Guides、Provider governance 或 Consumer-local Authority。

**Issue #206 新增 `review-project`，正式 Skill 共 16 项。** 用户可用“请全面评审当前项目”发起只读评审。这不表示任意真实 Consumer 已自动完成升级或业务回归，也不授予后续版本的 merge、release 或 deploy 权限。

稳定演进里程碑与历史原因由 `docs/project/project-evolution.md` 持有；精确 branch / Issue / PR / Actions / commit 状态始终从 GitHub 与当前 checkout 重新读取。

## 当前演进

**AI 驱动软件开发方法论产品边界重构已完成 S1～S3 Provider 收敛并发布为 `agentic-dev-v0.1.0`；后续 Consumer 反馈演进依次发布 `v0.2.0`、`v0.2.1`（Commit lifecycle）、`v0.3.0`（长期设计知识生命周期）、`v0.4.0`（长期知识健康治理与公共能力架构演进）、`v0.4.1`（增量构建、环境复用与最小必要验证）与 `v0.4.2`（实际变更与长期知识一致性）。**

本轮目标模型先后完成 Specification、Repository-wide disposition、P1～P4 能力验证、S1 Authority Freeze、S2 Subtractive Cutover 与 S3 Final Fresh Independent Review。`methodology-product-boundary-specification.md` 与 `methodology-product-boundary-implementation-plan.md` 已完成本轮临时 Authority 职责，现作为本轮历史规范 / 实施计划保留，不再参与 ordinary Provider runtime。

S3 Final Fresh Independent Review 在 exact candidate `c84d5ec2a6616a79629879bd4ef24f6584ad45c6` 上重新核验当前 Authority、15 个 canonical Skill、26 个 legacy obligations、RC-only 语义、Consumer-owned file preservation、retired runtime / dead locator、最小验证基础设施与 P2→S3 Skill subject 差异，结果：

- `Blocking=0`
- `Medium=0`
- deterministic repository contracts：9 / 9 PASS
- `skills/*/SKILL.md` 相对 P2 exact subject `4918846e411b9797fb705fa0b6695891f190a51e` 无内容漂移
- 真实 Consumer adoption：未验证，且不属于本轮完成门槛
- 当前 exact candidate 的远端 PR / Actions：未作为本轮 PASS Evidence

当前进入 **v0.1.0 后 Consumer 反馈演进阶段**。当前演进计划由 [`post-v0.1.0-consumer-feedback-evolution-plan.md`](post-v0.1.0-consumer-feedback-evolution-plan.md) 持有：后续工作划分为独立演进事项，每次只推进一项，按证据重新分析 → 必要的外部研究 → 方案收敛 → 实施 → 聚焦验证与必要复核 → 收口逐项完成。

上一轮 Issue #172 Gate A～G、旧 Release Candidate 与相关 Runtime Evidence 继续只作为历史 Evidence；原 Gate H、custom Release Builder 与旧发布路线不恢复。前置状态收口已经完成：Issue #172 已明确 superseded / completed 并关闭，不再作为当前能力设计入口。

### v0.2.0 最小发布验证

`agentic-dev-v0.2.0` 的发布内容候选冻结在 `995f218d7e1866e2c529e6b0710acf8a294e3883`。该 exact candidate 的最小发布验证结论为：

- 当前 deterministic repository contracts：13 / 13 PASS；
- disposable Consumer 使用标准 `skills@1.7.0` 安装当前 candidate，15 / 15 Skill 完整，Codex 目标 inventory 可见 15 项，Consumer-owned `AGENTS.md`、项目文档与 constraints 哈希保持不变；
- `agentic-dev-v0.1.0 → v0.2.0 candidate` 的显式 reinstall 路径完成有界验证：旧版本 exact-tag 安装得到 15 个 lock entry，升级后仍为 15 个 Skill，11 个发生内容变化的 Skill 被正确替换，Consumer-owned 文件保持不变；
- Codex native discovery 的直接 Runtime Evidence 复用 P1 exact subject `f5b1d90e8d3e642045f5ae57b6afb207f6cdbae3`：当前版本未改变 Skill inventory、标准 frontmatter 或 `.agents/skills/**` 安装边界，当前标准 installer / Codex-target inventory 验证也保持 15 / 15；按当前 WebCodex 边界不在 Runner 内重新启动 `codex-cli`；
- 本轮重点复核的开放式 Consumer Authority 解析、无正式 Execution Unit 的局部有界变更、嵌套独立仓库状态识别、Skill 不隐含特定 Consumer 项目结构四项语义均有当前 contract / fixture / Guide / Skill Evidence 支持；
- Fresh / Independent Review 在该 exact candidate 上重新执行，结果 `Blocking=0`、`Medium=0`。

以上只证明 Provider release 与 disposable Consumer 的有界安装 / 升级契约，不外推为任意真实 Consumer 的完整行为回归。正式发布仍以 exact release commit 的 CI 终态以及远端 `agentic-dev-v0.2.0` tag 绑定事实为准。

### v0.2.1 Commit lifecycle / History Convergence 修订

Issue #188 来自真实 Consumer `dygapp/jilinjobs-cms` 的 EU-68 及历史 EU 证据：Readiness、验证、debug / 修复等过程步骤容易被机械投影成永久 Git commit。实现 candidate `e21f207ebdcfa7bccccbf02079e28eff1f986db4` 将 Working State、Candidate Commit 与 Durable Integration History 分离，并把 History Convergence 纳入集成前责任；不建立 `1 EU = 1 commit` 规则。

本轮同时覆盖单仓、父仓忽略的嵌套独立 Component Repository 与 Git submodule：各仓独立拥有 commit / history 生命周期与授权，跨仓 exact combination 只在 claim 需要时记录；组件 SHA 改写会使旧组合 Evidence 失效，submodule 场景还必须同步父仓 `160000` gitlink。

最终实现 subject 的 deterministic repository contracts 为 14 / 14 PASS，Fresh / Independent Review 结果为 `Blocking=0`、`Medium=0`。发布升级 smoke 从远端 `agentic-dev-v0.2.0` exact tag 安装 15 个 Skill，再以当前 release candidate 覆盖安装；升级后仍为 15 个 Skill，仅 `execute-unit` 与 `converge` 内容变化，Consumer-owned `AGENTS.md`、项目文档和 constraints 哈希保持不变，lock 仍为 15 项。正式版本身份由远端 `agentic-dev-v0.2.1` immutable tag 与其绑定 commit 决定。

### v0.3.0 — 长期设计知识生命周期

Issue #189 / PR #190 的集成 commit 为 `7916045f858b8a0f34891056afe8b3994515c26f`。基于开放 Consumer-owned Current Authority 与单一语义 owner，补齐长期设计候选形成、合法 owner 回写、执行中发现、设计与实现 / 契约 / 测试一致性及 owner 退役的责任闭环。正式 Consumer runtime 仍只分发 `skills/**`，不创建独立 Design Skill、固定 Design 目录、Registry 或强制 ADR。

相对 `v0.2.1`，6 个 canonical Skill contract 发生变化：`clarify-architecture`、`technical-plan`、`slice-work`、`execute-unit`、`converge` 和 `review-change`；Skill inventory 保持 15 项。长期设计决定与必要取舍依据进入 Git 版本化 owner，Issue / PR 只承担过程 Evidence。设计责任模型见 `../architecture/skill-architecture.md`，Consumer 使用导航见 `../guides/design-knowledge.md`。

本版的有界升级 smoke 使用标准 `skills@1.7.0`：在 disposable Consumer 中先从远端 `agentic-dev-v0.2.1` exact tag 安装 15 个 Skill，再从待发布本地候选安装；15 项 lock 保留、只有上述 6 个 Skill 的内容变化，Consumer-owned `AGENTS.md` 和项目设计文档哈希不变。配套 deterministic repository contracts 为 16/16 PASS。该证据只支持 Provider 契约、分发与安装边界；Lotus PKI 的正常演进用于持续提供实际反馈，不设独立 Consumer Acceptance 阶段，也不把尚未发生的 Consumer adoption 声称为 PASS。正式版本身份由远端 `agentic-dev-v0.3.0` immutable tag 与实际绑定 commit 确定。

### v0.4.0 — 长期知识健康治理与公共能力架构演进

Issue #191 / PR #201 集成提交为 `d881bea9471fa8d0b7c389780472f42ab24e7472`。最终独立复核候选 `e0eb1ceeac397900f3d75c53ec9b244a37134e90` 与实际集成文件树完全一致。Fresh Independent Review：Blocking=0、Medium=0、Low=2；CI Run `45965753113` 在相同文件树的 merge ref 上 16/16 PASS。

知识健康治理采用按需 [Guide](../guides/document-governance.md)、Consumer-local 维护约定与现有 Skills；公共能力架构演进进入现有 canonical Skills 与 [Skill Architecture](../architecture/skill-architecture.md)。相对 v0.3.0，9 个既有 Skill 内容变化，inventory 保持 15；不新增独立治理 Skill、强制阶段或运行时。发布前标准安装升级 smoke 验证了旧 exact tag 到本地精确候选的 15/15 Skills、lock 与五类 Consumer 自有资产保全。行为证据仅覆盖代表性决策、责任路由与计划，不证明原生 Skill 发现、长期收益或真实 Consumer adoption。正式分发身份由远端 `agentic-dev-v0.4.0` immutable tag 与实际绑定 commit 决定。

### v0.4.1 — 增量构建、环境复用与最小必要验证

Issue #203 的长期语义进入三个既有 canonical Skills 与按需 Guide；保留项目本地约束、真实验证义务和局部直接执行路径，不新增 Skill、分级或强制流程。

独立复核对象 `866faea7e8b6d2f8f5ebc57a3431b4ab469ea541`：Blocking=0、Medium=0、Low=0；17/17 deterministic repository contracts PASS。标准 `skills@1.7.0` 隔离升级 smoke 从远端 v0.4.0 exact tag 到该候选，15 项 Skill 与 lock 清单一致，只有 `slice-work`、`execute-unit`、`converge` 内容变化，Consumer-owned AGENTS、设计、政策、代码及本地 Skill 哈希不变。该证据不证明实际 Consumer 提速、原生 Skill 发现或真实 adoption。正式标签已绑定 `bf67de014489be3300886dbd8b79d7bab4995c05`。

### v0.4.2 — 基于实际变更的长期知识与实现一致性收敛

Issue #205 的长期执行责任由 `converge`、`review-change` 与按需知识健康 Guide 持有；依据最终实际差异发现受影响的知识、消费者和长期验证入口，双向核对并限定完成声明。不新增 Skill、固定阶段或例行全库评审。

独立复核对象 `af34c311f2187b981b42c787380832ed22233b11`：Blocking=0、Medium=0、Low=0；17/17 deterministic repository contracts PASS。标准 `skills@1.7.0` 隔离升级 smoke 从远端 v0.4.1 exact tag 到该候选，15 项 Skill 与 lock 清单一致，只有 `converge`、`review-change` 内容变化，安装内容与候选一致，Consumer-owned AGENTS、设计、政策、代码及本地 Skill 哈希不变。仅证明有界语义契约及分发边界，不证明真实 Consumer 行为改善或原生 Skill 发现；正式版本身份由实际远端标签绑定决定。

### v0.5.0 — 人工发起的项目综合评审

Issue #206 把通用检查方法放入 [`review-project`](../../skills/review-project/SKILL.md)。用户只需表达评审意图，项目事实由 Agent 从本地恢复。可在没有待合并变更、没有可靠上次基线时评审现行交付。普通开发与具体变更复核维持原有边界。

实现候选 `ee666801bdef4488ef83553be64e14b50b689403` 通过独立复核与 17 项仓库测试。标准 `skills@1.7.0` 从远端 v0.4.2 标签升级到该候选，锁文件由 15 项增至 16 项，原 15 项内容哈希和五类项目自有文件不变。[短请求验证](../research/project-review-comparison.md)使用已安装清单模拟宿主，不代表原生自动发现或真实项目验收。

## 已完成阶段与当前收敛

Gate P1 — 标准 Skills Distribution 可行性验证已在 exact SHA `f5b1d90e8d3e642045f5ae57b6afb207f6cdbae3` 完成 Fresh Independent Review（`Blocking=0`、`Medium=0`）。Evidence：

- `../research/standard-skills-distribution-feasibility.md`

P1 已确认 GitHub exact tag + 标准 Skills CLI + `skills-lock.json` + Codex native discovery 可以承担普通安装路径；arbitrary commit SHA URL 不是标准 CLI 支持的安装 UX，无版本 generic `update` 也不作为已验证升级协议。

Gate P2 — Canonical Skills 重构已在 exact Skill subject `4918846e411b9797fb705fa0b6695891f190a51e` 完成 Fresh Independent Review（`Blocking=0`、`Medium=0`）。Evidence：

- `../research/canonical-skill-semantic-migration.md`

P2 已完成 15 个 canonical Skill 的语义迁移，移除旧 Release composition metadata 与 Provider docs runtime dependency；28/28 旧 release-input owner 已有明确投影 / disposition；标准安装、Codex native discovery 与 15/15 代表性 behavior semantic grading 均通过。

Gate P3 — Guides / Bootstrap / Navigation 已在 exact candidate `c104b58de4cb5ea78db8e408c8fe37480256a6ef` 完成 Fresh Independent Review（`Blocking=0`、`Medium=0`）。Evidence：

- `../research/methodology-guide-bootstrap-navigation-evidence.md`

P3 已完成 Guide 的 Human + AI 按需导航重构、greenfield Bootstrap、Existing Project 最小 adoption、exact-version Guide locator 和三类 next-step AI 行为验证。Greenfield 首次长任务存在一个非阻塞 Runtime limitation：目标工件已真实建立，但原 Agent process 未正常返回终态；独立只读收口与 Codex native discovery 已验证实际完成边界。该 limitation 不通过增加新的 Bootstrap Framework 解决。

Gate P4 — Consumer-local Constraints 最小方案已在 exact candidate `f7fc76396e50f8524873ba38121564e8031de125` 完成 Fresh Independent Review（`Blocking=0`、`Medium=0`）。Evidence：

- `../research/consumer-local-constraints-minimal-evidence.md`

P4 已冻结第一版最小约定：root `AGENTS.md` 承担极少量 repository-wide stable policy；nested `AGENTS.md` / 宿主原生 scoped instructions 承担 path / module policy；Consumer-local policy docs + 薄 locator 承担 activity / semantic policy；verified no-match 正常继续，broken / uncertain locator fail closed。Codex local 与 ChatGPT + WebCodex 均有验证路径，Skills 安装不覆盖 Consumer policy。

Disposable fixture 没有暴露前三种简单机制的缺口，因此按冻结前置条件没有触发真实软件 Consumer applicability challenge，也没有进入 metadata/filter 设计。旧 `rule-activation-guide.md` 与 `consumer-local-rule-activation.md` 已退出。

S1 Authority Freeze 已在 exact candidate `9a86785f613b50e48b868cdcec272a739011bb8e` 完成 Fresh Independent Semantic Review：`Blocking=0`、`Medium=0`。两项 Low 只作为 backlog；远端 PR / Actions 与真实 Consumer adoption 保持未验证，不阻塞本轮 Provider 收敛。

S2 已完成两步减法切换：

- `60bfa2a17e353bd888dbfafa9e1802fc14ae758e` — Provider governance 直接化，根 Bootstrap 不再执行 Method selector / Rule Discovery；
- `0c7f7f8483076eb5ae1410e09ff6a37705e0ce16` — 删除旧 Method / Rule / Capability / Release / Eval 基础设施，建立最小 deterministic tests 与单一 CI。

旧 Provider `rule-discovery lint`、Project Capability Profile、custom Release Builder / installer、authenticated batch model acceptance 与旧 workflows 已退出 Current tree，不保留兼容运行入口。

S3 — Minimal Validation / Final Fresh Independent Review 已在 exact candidate `c84d5ec2a6616a79629879bd4ef24f6584ad45c6` 完成：`Blocking=0`、`Medium=0`。本轮基础设施重构至此结束。

普通 Provider 修改不再要求 Method / Rule Discovery、批量模型自测或多级 Gate。WebCodex Runner 继续禁止直接或间接调用 `codex-cli`；只有未来 claim 明确依赖 Codex-specific Runtime Under Test 时，才在非 WebCodex 独立子任务中临时授权。

完成声明严格限定为：**Provider 极简切换完成，可供采用**。

## 后续演进事项

当前顺序暂定为：

1. **Skill 与项目权威的适配边界**：已完成并集成；Issue #183 / PR #184 保存方案、Review 与实施 Evidence，integration commit 为 `1cf3901d1096ca998a16923363c29f663bc8e1a2`；
2. **小规模变更的执行粒度**：已完成并集成；Issue #179 / PR #185 保存反馈、实施与验证 Evidence，integration commit 为 `765ed1e48c4840402cfe13e8ce5c60cd342c020c`；
3. **多仓库项目的工作区与权威边界**：已完成并集成；Issue #181 / PR #186 保存方案、验证与 Review Evidence，integration commit 为 `b9ebbecf485192532071a4b25c1894ce18f327f6`；
4. **自动化验证路径与本地 Docker 资源生命周期**：以 Issue #180 为反馈起点，形成 [GitHub Actions 自动化验证](../guides/github-actions-automated-verification.md)与可独立用于非 GitHub 仓库的[本地 Docker 自动化验证](../guides/docker-automated-verification.md)两条按需向导；未新增通用 Docker Skill 或 Provider 编排器，真实 Consumer 的多轮构建、缓存与磁盘回收效果尚未验证；
5. **Git Commit 生命周期与集成历史收敛**：Issue #188 已完成；实现 candidate `e21f207ebdcfa7bccccbf02079e28eff1f986db4` 通过 14 / 14 contracts 与 Fresh / Independent Review，覆盖单仓、嵌套独立仓和 submodule，并作为 `agentic-dev-v0.2.1` 的唯一 runtime semantic delta 发布。
6. **长期设计知识的形成、归属与收敛**：源于 Issue #189 的 Consumer 反馈，采用现有 canonical Skills 与开放 Consumer-owned Current Authority，解决单 EU 长期设计形成、合法 owner 回流及 Design / Code / Contract / Tests 一致性；长期决定与必要取舍理由保存在 Git 版本化 Architecture / Skills，未新增 Design Skill、Registry 或独立 ADR。本项通过 `agentic-dev-v0.3.0` 分发 Provider 契约，不表示真实 Consumer adoption PASS。
7. **长期知识健康治理与公共能力架构演进**：Issue #191 / PR #201 的 Provider 契约已集成，版本分发以 `agentic-dev-v0.4.0` exact tag 为准。A/B 有界验证与独立复核完成，保持 15 个 Skill；Lotus PKI 项目仓已声明采用 v0.4.0，真实应用观察仍由 Consumer 负责，不将其作为 Provider 发布前置。
8. **增量构建、环境复用与最小必要验证**：Issue #203 已完成 Provider 收口并发布 `agentic-dev-v0.4.1`；真实 Consumer 应用观察另行授权。
9. **基于实际变更的长期知识与实现一致性收敛**：Issue #205 的 Provider 契约及独立复核已收口，分发身份以 `agentic-dev-v0.4.2` exact tag 为准；不重复 Consumer 已有事实验证，不将真实 Consumer adoption 作为发布前置。Issue #202 后续独立评估。
10. **人工发起的存量项目综合评审**：Issue #206 的[三组对照和短请求验证](../research/project-review-comparison.md)区分了评审表现和人工启动成本。由 [`review-project`](../../skills/review-project/SKILL.md) 承担执行，[指南](../guides/document-governance.md#人工发起项目综合评审)仅作导航。未验证实际重建、跨项目泛化或真实项目长期收益。

该顺序不是永久 Roadmap。每个演进事项收口后必须基于届时最新 Repository / Consumer Evidence 重新判断后续事项，允许调整、拆分或删除，不为了“一次规划完整”同时展开多个事项的详细分析和设计。

演进事项 6 的长期设计责任与取舍由 `../architecture/skill-architecture.md`、直接相关 canonical Skills 与 `../guides/design-knowledge.md` 承担；Issue #189 / PR #190 仅作讨论和验证 Evidence。对新的设计需求仍应判断 Consumer-local owner 与实际能力缺口，不预设独立 Design Skill、中央 Registry 或 Consumer 固定目录。后续发布 / Consumer adoption 必须另外取得对应的精确版本与适用验证证据。

## 已知约束

- P1～P4 的历史 Evidence 继续支持未变化的 exact Skill subject；跨 subject 复用必须证明差异不影响 claim；
- `skills/**` 是唯一正式 Consumer runtime product，Guides 只按需导航；
- Consumer-local Product / Requirement / Architecture / technology policy / authorization / current state 不得被通用 Skill 吸收；
- WebCodex 不调用 `codex-cli`；
- post-v0.1.0 演进一次只推进一个演进事项；Issue 中已有判断和候选方案只作为 Evidence，不直接成为 Current design；
- S3 review subject `c84d5ec2a6616a79629879bd4ef24f6584ad45c6` 的完成结论不依赖远端 PR / Actions；后续 integration / release 状态必须从 GitHub 当前事实重新核验；
- 真实 Consumer adoption 明确保留为未验证状态，不得从 Provider S3 PASS 外推。

## 状态归属

- Repository live state：GitHub 与当前 checkout 的 Git facts；
- 项目使命 / 核心要求：`project-charter.md`；
- Provider Bootstrap：根 `AGENTS.md`；
- Provider 直接治理：`../governance/**`；
- Consumer runtime product：`../../skills/**`；
- 人与 AI 的按需方法导航：`../guides/**`；
- 当前产品边界：`project-charter.md`、根 `AGENTS.md`、`../architecture/skill-architecture.md` 与本 Roadmap；
- 本轮已完成的产品边界规范 / 实施计划：`methodology-product-boundary-specification.md`、`methodology-product-boundary-implementation-plan.md`，仅作为历史收敛依据；
- Repository-wide disposition Evidence：`../research/methodology-product-boundary-asset-disposition.md`；
- 当前 evolution / next responsibility：本 Roadmap；
- post-v0.1.0 Consumer 反馈演进事项与逐项闭环协议：`post-v0.1.0-consumer-feedback-evolution-plan.md`；
- 演进事项 1 已完成 Evidence：GitHub Issue #183 / PR #184；
- 演进事项 2 已完成 Evidence：GitHub Issue #179 / PR #185；
- 演进事项 3 已完成 Evidence：GitHub Issue #181 / PR #186；
- 演进事项 4 已完成 Provider 文档层 Evidence：GitHub Issue #180 与对应 Guides；
- 演进事项 5 已完成 Evidence：GitHub Issue #188、implementation candidate `e21f207ebdcfa7bccccbf02079e28eff1f986db4` 与 `agentic-dev-v0.2.1` release binding；
- 演进事项 6 长期语义：`../architecture/skill-architecture.md`、相关 canonical Skills 与 `../guides/design-knowledge.md`；Issue #189 / PR #190 仅作历史过程 Evidence，发布身份由 `agentic-dev-v0.3.0` exact tag 持有；
- 演进事项 7 的长期语义由实际 Skill / Architecture / Guide owner 承担；[历史演进计划](knowledge-health-and-architecture-evolution-plan.md) 已退出活动职责；Issue #191 / PR #201 保存过程 Evidence。
- 演进事项 8 的过程 Evidence：Issue #203；长期语义由相关 canonical Skills 与按需 Guide 持有。
- 演进事项 9 的过程 Evidence：Issue #205；本项范围与验收依据见演进计划，长期执行语义由相关 canonical Skills 持有。
- 演进事项 10 的评审责任由 `review-project` 持有，准入理由见 [Skill 产品工程规范](../architecture/skill-architecture.md#8-准入)。
- 稳定历史里程碑：`project-evolution.md`；
- 历史研究与旧模型 Evidence：`../research/**`；
- bounded change 的精确 commit / Review / Actions Evidence：Git / GitHub 对应对象。

Roadmap 不复制完整规范、Skill procedure、历史实施日志或完整 Review Evidence。
