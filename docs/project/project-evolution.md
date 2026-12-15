---
id: project:evolution
type: project
status: active
---

# Project Evolution

## 1. 目的

本文件只保存对理解 `agentic-dev` 当前设计仍有长期价值的**稳定演进里程碑摘要**。

它不是实施日志，也不复制 Issue / PR / Actions 的过程记录。每个阶段的完整实验、Gate、Review 和 commit 证据可以通过历史对象追溯；**长期有效的项目决定与必要的设计取舍依据必须保存在 Git 版本化的当前 owner 内**（例如本目录、Architecture 或 Skills），不能要求恢复者从 Issue / PR 重新拼装当前真值。本文件仅提炼已经成立、对理解当前设计仍重要的稳定演进结果。

## 2. 真实 Consumer 验证建立项目方向

早期 `agentic-dev` 通过真实 Consumer 验证，而不是只在方法仓库内部自洽：

- Issue #18：首个真实 Greenfield Consumer 实验，验证新的 Agent 能从 Consumer Repository Authority、需求、Method 与按需 Skill 启动真实项目；
- Issue #33：Existing Consumer 持续演进实验，验证已有项目能够从自身持久化 Authority 与 Roadmap 恢复，而不是重复 Greenfield bootstrap；
- 后续 Consumer Evidence 持续证明：Consumer 项目事实必须保留在 Consumer，自上游采用的能力必须本地固化，ordinary runtime 不能持续依赖 upstream。

这一阶段奠定了“reusable capability + Consumer-local Authority”的长期方向。

## 3. Engineering Capability Foundation

Consumer Evidence 逐步推动项目从“通用方法 + Skills”扩展为更明确的工程能力体系，重点验证了：

- implementation minimality；
- surgical diff scope；
- technology / verification profile；
- Consumer override / local Authority；
- exact-head Current Evidence。

Issue #52 等真实采用证据明确保留了一个重要边界：Consumer 选择性固化 reusable capability，但不复制 `agentic-dev` Project Roadmap、Foundation 状态、PR / Issue / Experiment 项目事实。

## 4. Rule Governance v2 — Consumer-local first

Issue #92 把规则治理的目标从“上游仓库内部如何更好发现规则”进一步收敛为：

> 规则治理、发现和激活必须能在真实 Consumer 中本地持续发挥作用，而不是形成 ordinary runtime 的上游依赖。

该阶段形成并验证了 Consumer-local-first 的设计方向、按职责加载、显式 baseline adoption / upgrade、local override 与 fail-closed 等关键思想。

## 5. V3 — 知识与能力所有权收敛

Issue #94 组织了 V3-01 ～ V3-08 的系统收敛：

- 知识与能力所有权模型；
- 当前仓库所有权审计；
- Consumer 初始化 / adoption / upgrade / ordinary runtime 生命周期；
- Skill 重分类与准入；
- 面向 Agent 的结构化资源模型；
- 资源发现架构；
- `agentic-dev` self-adoption；
- Consumer 验证与持续有效性。

随后 Issue #118 执行独立复核。V3 的价值在于明确了 semantic owner、Consumer-local lifecycle、发现失败关闭与 Evidence 泛化边界；它也暴露了 Reviewed Discovery Map / Catalog 等派生中心索引的同步和上下文成本。

V3 最终 Closure baseline 成为 V4 重构起点。

## 6. V4 — 分布式 Rule Discovery Foundation

Issue #122 启动减法优先的 Foundation Rebuild，主动放弃需要人工与规则正文同步的中央 Map / Manifest / Catalog。

V4 建立当前 Rule Discovery 基础：

```text
current task facts
→ bounded task signals
→ local deterministic Rule Discovery
→ small {id, path} candidates
→ read candidate bodies only
→ semantic applicability confirmation
```

核心结果包括：

- Rule metadata 与正文同文件；
- 全量 Rule metadata 不进入 ordinary LLM context；
- locator-only progressive disclosure；
- task signals 三态与 bounded token；
- deterministic / fail-closed discovery；
- Consumer ordinary runtime 使用 Consumer-local Rules / Discovery；
- 当前工作树删除被取代的 V1～V3 runtime 发现资产。

V4 closure baseline：`3098f17b5661fbd4edbbaf1080ed4b4f5759e0d8`。

## 7. Capability Model v2 — 能力类型与双视窗

V4 后的真实可用性复核发现：Rule Discovery 已稳定，但 Method / Skill / Rule / Guide 的长期边界、Agent process entry 与 Human View 仍不完整。

Issue #124 / PR #125 形成 Capability Model v2：

- `Single Semantic Ownership, Multiple Views`；
- Method 成为可扩展的一等复杂工作过程模型；
- Skill 成为责任明确后的有界执行能力；
- Rule 成为可独立于 Skill 存在的横切条件性 policy / constraint / invariant；
- Rule 明确支持 Consumer-local specialization；
- Consumer Adoption / Upgrade 提升为正式 Method；
- Guide / README 纯化为 Human View；
- Agent Bootstrap 建立 Method Selection、Skill discovery 与 Rule Discovery 的闭环。

PR #125 于 integration commit `e5488fd22a078ab59a427e36ef9a20af935fc63f` 合并，Issue #124 completed。

## 8. Project Knowledge Model — Project / Capability 分界

Capability Model v2 集成后继续复核发现：部分 Architecture 仍混入 `agentic-dev` 当前 Repository instance，例如 Method selector mapping、Skill inventory/count 与 AI Development-specific phase identity；同时 `docs/project/` 只剩 Roadmap，导致项目使命、当前 capability instance 和稳定演进历史缺乏明确长期 owner。

Issue #126 / PR #127 建立 Project Knowledge Model：

- `docs/project/**` 只拥有当前 Repository 自身的使命、核心项目需求、capability instance、Roadmap 与稳定演进摘要；
- `docs/architecture/**`、`docs/methods/**`、`skills/**`、`docs/rules/**` 与对应 tool contract 继续只拥有可复用 capability；
- 正式确立 **Project 不传播，Capability 传播**；
- Method selector instance 移入 Project Capability Profile；
- Skill inventory/count 退出 Skill Architecture；
- Method-specific phase identity 回归具体 Method；
- Rule Discovery exact runtime locator 只由 Project Capability Profile 持有；
- Consumer Adoption / Upgrade 明确不复制 upstream Project state，Consumer 必须建立自己的 local Project Knowledge / capability instance；
- deterministic contracts 防止实例信息重新漂回 Architecture / Bootstrap。

PR #127 以 exact candidate Head `5a2e59f5ae248fb2cf288c6521d8a9903ae8b68b` 通过 50 / 50 deterministic tests、Rule Discovery regression、高影响边界复核与 Convergence，并于 integration commit `10397cf00914fcfd6d71fd2ad6be6b89618dde8a` squash merge。

这一阶段没有改变 V4 Rule Discovery 核心运行语义，而是补齐 reusable capability 与 `agentic-dev` 自身 Project Knowledge 的长期 ownership 边界。

## 9. Model Collaboration Capability & Adoption v1

Issue #129 / PR #132 将历史 `experiment/codex-multi-model-collaboration`、Issue #71 Consumer model-routing Evidence，以及当前 Rule Discovery / Fresh Context / Project Capability Instance 架构重新收敛为正式、可选配的 Model Collaboration capability。

这一阶段形成的长期边界包括：

- `architecture:model-collaboration` 拥有 deterministic-first、能力层级、Primary responsibility、Authority-preserving handoff、single-writer、独立 review、Evidence-based escalation、requested-vs-observed runtime claim 与 single-agent fallback 等 reusable semantics；
- `method:model-collaboration-adoption` 只负责在 collaboration semantics 已经进入 Consumer-local Authority 后，探测 runtime、选择 strategy、投射 local config / policy、建立 instance、验证并启用或 fallback；
- `method:consumer-adoption` / `method:consumer-upgrade` 继续拥有 upstream reusable semantics 的首次接受与 baseline delta assessment，专用 collaboration Method 不得重新实现或绕过这一 Gate；
- `Project Capability Profile` 只记录 Repository-local selector / instance，不复制 reusable capability body；`agentic-dev` 自身当前 collaboration instance 仍为 `disabled`；
- Codex 配置与角色 profile 被保留为带核验日期的 Human Reference，不把平台专项 schema、模型名或 `.codex/` 物理结构提升为跨 Repository Authority；
- “协作链路可以安全启用”与“协作更省、更快或应成为默认策略”被拆成 functional enablement 与 efficiency / preferred-default 两类不同 claim；效率结论必须有可比单 Agent baseline 支撑；
- 旧实验中静态配置成功但 child collaboration smoke 失败的结果继续作为 Evidence，不能被改写为 runtime PASS；真实 child-thread、single-writer runtime behavior、observability 与 fallback 仍需每个 Consumer 在 adoption 时重新验证。

本轮还沉淀了一条通用 capability 分类经验：一个自然语言需求可能同时包含 reusable capability semantics、upstream semantic acceptance、local instance establishment、Consumer-local policy 与 Human View，不能先选文档类型再强行归类。新增 Method 通过 admission gate 后还需要做 **Method composition review**，检查它的前置条件、失败返回、完成结果以及是否侵占相邻 Method 已有 Gate。

PR #132 candidate exact Head `2d6b093696bbd97d5c43a265173afc9954a7008f` 通过 Rule Discovery Run #94 与独立复核（未解决 Blocking / Medium = 0 / 0），随后于 integration commit `385204c8605dd58584ec18456ab8a97d6282b515` squash merge；Post-Integration Rule Discovery Run #95 PASS，Issue #129 completed。

## 10. Software Project Clarification v1

Issue #133 / PR #134 补齐普通软件 Consumer 在多个 Feature 进入 Specification 之前，如何建立或重建长期 Requirement / Architecture Context 的项目级澄清能力。

这一阶段没有把 `jilinjobs` 历史流程当作成功模板，而是将其作为带失败历史的混合 Evidence，提炼可复用机制并显式保留失败教训。长期结果包括：

- 新增 `method:software-project-clarification`，生命周期为 `Establish Context → Requirement Clarification → Architecture Clarification? → Clarification Convergence`；
- Requirement Clarification 负责从原始、Legacy、冲突或碎片化输入中提取并确认长期 Product / Domain 事实，将确认结果提升并回写到真实 Requirement / Domain owner，而不是建立需要长期同步的派生中间层；
- 高风险 baseline 重建、批量语义变换与多 Authority 冲突合并在 Ready 声明前必须执行 independent semantic review，避免结构化迁移或实施者自证静默创造业务事实；
- Architecture Clarification 被限定为条件阶段：只有多个当前或预期 Feature 在可靠 Specification 前共同依赖尚未解决的长期 architecture driver 时进入；v1 只固化 bounded、conditional、anti-BDUF 的最小 contract；
- `method:ai-development` 明确保持 Feature / change 级职责；Feature-local ambiguity、Specification、Technical Planning 与项目级 Requirement / Architecture Clarification 通过真实长期 owner 组合，不形成平行 Authority；
- 新 Method 存在于 reusable Method corpus 不等于 `agentic-dev` 自身采用；`project-capability-profile.md` 未注册该 Method，Consumer 只有在显式 adoption / upgrade 后才建立 local selector mapping；
- 没有因为新增 Method 自动增加 Requirement / Architecture Skill、Clarification Rule、默认 Handoff Artifact 或固定 Consumer 文档 schema；
- `using-agentic-dev` Human Guide 同步解释两层 Clarification、适用边界、Consumer-local adoption 与当前 Architecture Clarification Evidence maturity，但不成为第二套规范 owner。

PR #134 在 Method Boundary Design、adversarial review、focused re-review、semantic consistency review、Human Guide alignment review 与语言规范检查后，于 integration commit `6fdcf628abfac3eb306fc9acfce303fd7aee245e` squash merge；Post-Integration Rule Discovery Run #106 PASS，Issue #133 completed。

这一阶段进一步确认了一条长期边界：**面向 Consumer 的 reusable Method 不应因为被 `agentic-dev` 定义，就自动反向成为 `agentic-dev` 自身 capability evolution 的默认流程。**

## 11. Requirement Baseline Establishment & Architecture Clarification Split v1

Issue #138 / PR #139 在 Software Project Clarification v1 的基础上识别出一个更具体的缺口：虽然 v1 已经拥有正确的 Authority-first 与 Clarification 原则，但仍没有完整回答一个新项目如何从 Raw Project Inputs 建立可持续使用的 `docs/requirements` Requirement Baseline。

这一阶段继续使用 `jilinjobs` 的多轮需求分析历史作为混合 Evidence，而不是成功模板，并把用户实际遇到的无限问答、确定性结果被重复确认、README / index 可能职责重叠等问题提升为可复用设计输入。

长期结果包括：

- 将 `method:software-project-clarification` 拆分为两个独立 work kind，并删除旧 super-method，不保留 compatibility layer；
- `method:requirement-baseline-establishment` 正式拥有 `Raw Project Inputs → Requirement Baseline Ready`，包括 source / Authority scope、Requirement fact extraction、Capability / ownership、Requirement Authority structure、Question Gate、Human Review 与 convergence；
- Requirement 会话采用 `Derive → Default → Ask → Review`：Authority 可回答或已确认事实可唯一推导时不问；缺少 Evidence 时不通过审核 / 通知 / 版本 / 归档 / 同步等否定式穷举让人工逐项证明不存在的功能；真正 material blocking ambiguity / conflict 才升级 Human Authority；
- Capability 完成后优先整体 Human Review，而不是把人工变成逐字段 Requirement Generator；Clarification Depth Stop 阻止 Requirement 问题下钻到字段、按钮、API、数据库、缓存、类 / package 等普通 Design 层；
- 新增 `architecture:requirement-authority`，把 Requirement Human Navigation、Requirement Authority Index 与 Requirement Fact Authority 明确拆开；推荐 `docs/requirements/{README,index,overview,business,aspects,non-functional,analysis}` 作为 Human IA，但不硬编码为跨 Consumer runtime schema；
- 横向 Aspect 只有在跨多个 Capability、具有独立业务 / Acceptance 意义且不能合理归属单一 owner 时才建立；`analysis/` 默认非 Authority，派生视图可再生时不形成第二套长期同步对象；
- `method:architecture-clarification` 成为独立、条件性 Method；简单项目或已有充分 Architecture Context 的项目可以在 `Requirement Baseline Ready` 后直接进入 `method:ai-development`；
- `method:ai-development` 分别把系统性 Requirement Baseline gap 与 systemic Architecture gap 返回各自长期 owner / Method，不再依赖模糊的“项目级澄清”责任；
- 当前没有因为新增 Method 自动创建 Requirement / Architecture Skill；是否 Skill 化继续等待真实 Consumer 中稳定、可独立调用、能显著减少重复错误的 procedure Evidence。

Issue #138 记录了当时的讨论与设计 Evidence，PR #139 是本次 capability 集成载体；本节保留已形成的长期边界摘要，当前有效规范仍由当前版本化 owner 承担，精确 integration commit 与 Actions / Review Evidence 可以从历史恢复，Project Evolution 不复制瞬时执行状态。

这一阶段进一步确认：**对于 AI 驱动的新软件项目，Requirement Baseline Establishment 是 Feature Development 的上游 Project Establishment work kind；Architecture Clarification 是条件性的独立 work kind，而不是新项目必须机械执行的固定阶段。**

## 12. Review Governance vNext — Failure-driven Authority-chain Review

Issue #140 的 Consumer Validation 与 `dygapp/jilinjobs-cms#155` G1～G7 提供了新的跨层 Review Evidence：Requirement / Documentation Authority 的 Authority-first、single semantic ownership 与 source-role separation 能支持大型 Consumer 的文档重建，但各层分别自洽并不能保证整条 Authority chain 已经可再生、可替换或保持 Current。

Consumer G1～G6 记录 25 个 primary Failure Evidence，G0 记录 7 个 supplemental governance / adoption Evidence。G5 在此前多个 Gate 已分别通过后仍发现 Requirement / Domain → Specification observable projection、Interface semantics、Historical Migration Specification orphan 与 responsibility split 等跨层缺口；G6 又发现 canonical migration workspace 把 mutable implementation inventory 混入 Current recovery surface。修复后，独立 Fresh Context 的 R1～R6 达到 PASS；其中 Backend / Public Renderer substitution 只属于 design / contract completeness dry-run，不是替代实现已经构建运行的证据。

Issue #141 / PR #142 将这些 Failure Evidence 转化为最小 upstream capability evolution：

- 不新增新的 Review Method 或 artifact-specific Review Skill，而是在现有 `skill:review-change` 内增加有边界的 Authority-chain semantic review；
- 高影响 Authority work 显式挑战 Current owner transition、single semantic ownership、downstream observable projection、declared replaceability seam、Authority / implementation / verification conflict classification 与 source role / evidence promotion boundary；
- 对 bulk Authority restructure、replaceability、major Specification / Interface convergence、heterogeneous reconstruction 与 high-impact semantic migration 增加 bounded code-holdout / regenerability challenge，普通 PR 不自动执行 full regenerability；
- C1 不建立平行 micro-rule，而是扩展既有 `rule:authoritative-artifact-lifecycle-review`，把 owner replace / retire / archive 或 lifecycle closure 后的 locator、selector、verification consumer 与 durable current-state wording 纳入 transition completeness；
- Historical / archive / provenance 中明确的非 Current retired reference 被保留为合法 Evidence，避免把全仓旧字符串扫描错误包装成 hard invariant；
- C2 / C3 / C4 / C5 / C7 首先进入 Review procedure；C6 “verification should validate invariants, not mutable inventories” 保持 Held，等待更多跨 Consumer / technology Evidence；
- deterministic tooling 只保留 targeted retired reference、dead locator、selector / link integrity 等候选方向，不恢复中央 owner registry、retired-owner catalog 或其他需要与 Authority corpus 同步的 runtime index。

这一阶段进一步确认：**Review Governance 的成熟方向不是不断增加细碎 Rules，而是用少量强 invariant、结构化 semantic review procedure 与 Evidence-supported deterministic checks组合；真实 Consumer failure 决定 Promotion / Hold / Reject，而不是从理论完整性反推 capability。**

## 13. Human Review Capability v1 — Authority-preserving Human Confirmation

Issue #144 / PR #145 在 Requirement Baseline、Feature Specification、Architecture Clarification 与 Technical Planning 之间补齐一个横向 Human Review capability，而没有新增强制 Human Review Method 或持久业务建模层。

这一阶段形成的长期边界包括：

- `architecture:human-review` 拥有 Review Draft、临时派生视图、反馈分类、Authority 回写、完成条件与显式交付投影的长期契约；
- `skill:human-review` 只负责执行该契约，不取得 Product / Requirement / Specification / Architecture / Technical 事实所有权；
- 默认评审介质是结构化 Markdown Review Draft；流程图、泳道图、状态图、关系图、矩阵、架构图等只在明显提升人工理解时按需生成，并保持可删除、可再生、非 Authority；
- Human feedback 区分展示反馈、语义修正、新增长期决定与未决问题；durable semantic change 必须进入真正 owner，完成真实写入、重新读取和 Review Draft 再生成后才能声明评审完成；
- 缺少写权限时允许返回待回写动作，但状态必须保持“待权威回写 / 评审未完成”，不能把“人工已经决定”误写成“Current Authority 已更新”；
- `delivery_target = none` 是默认；HTML / DOCX 只有显式请求时生成，交付投影不得反向拥有或修改业务语义；
- Human Review 按风险触发，普通局部、可逆、低风险工作不增加固定人工审批；
- `human-review` 与 `review-change` 明确分离：前者帮助人理解和确认 Consumer 项目语义，后者独立检查 Repository change；二者均不自动授予 merge / release / deploy。

Gate E 在真实 `jilinjobs-cms` Authority 上验证了 Requirement / Specification / Architecture review、跨模块生命周期视图、HTML / DOCX 显式投影和真实 Human confirmation；本次真实反馈为“确认，无语义修改”，因此没有把未实际发生的 durable semantic correction → true-owner writeback 正向分支夸大为已验证 runtime Evidence。

Issue #143 Candidate A 随后补齐 `docs/guides/human-review.md` Human View，使人类可以理解和使用该 capability，同时继续保持 Guide 不参与 ordinary Agent runtime、不复制 Architecture / Skill / Method 规范语义。

这一阶段进一步确认：**人工评审的价值来自让人能够理解、纠偏并把长期决定返回唯一 Authority，而不是增加一份需要长期同步的评审文档或把每个阶段变成人工审批。**

## 14. 当前演进原则

从当前阶段开始，项目演进遵守：

- 当前工作树表达当前有效 owner，不为历史模型保留兼容 Runtime；
- `skills/**` 是唯一正式 Consumer-facing runtime product，Guide 只承担按需方法理解、Bootstrap 与导航；
- Consumer 始终拥有自己的 Product / Requirement / Architecture / current work、技术政策、授权和本地约束；
- Provider 自身只保留少量直接 governance，不恢复 Method selector、Project Capability Profile、Rule Engine、Rule Discovery、Capability Runtime、custom Release Builder 或批量模型 grader 作为 ordinary work 前置；
- reusable capability 继续以真实 Consumer Evidence 驱动，而不是理论扩张；简单机制能够解决的问题不新增 metadata、registry、discovery 或 orchestration；
- ordinary Provider 修改采用与声明匹配的最小 deterministic validation；只有持续塑造 Agent 行为的高影响 Authority / Skill / governance / 产品边界变化才要求 Fresh / Independent Review；
- 历史细节从 GitHub Issue / PR / Git 与 Research Evidence 恢复，不复制到 ordinary Fresh Context，也不因为旧机制曾经有效就继续维持其 runtime identity；
- 对新项目需求建立，问题数量不是成熟度指标；AI 应优先提取、推导、应用已确认默认并形成可 Review 的 Requirement Baseline，只把真实需要 Authority 的决定升级给人；
- 真实 Consumer adoption 是产品反馈与兼容性 Evidence，不再自动成为每次 Provider 内部重构的固定完成 Gate。

## 15. Runtime closure、核心边界与验证可信度收敛

2026 年 9 月的连续演进进一步把 current runtime 与项目边界从历史探索状态收敛为可恢复、可验证的正式能力：

- Issue #143 的 systematic historical mining 完成后，Project Terminology Governance 与 Data Migration Governance 进入正确 canonical owners；历史材料退出持续主动扫描，不再作为普通 runtime 输入；
- Issue #157 / PR #158 建立 GitHub Agent Workflow Human View，并增强 external-write identity / idempotency 与人工介入必要性治理；
- Issue #162 / PR #163 建立 Chat Repository Bootstrap / execution transport closure，把旧 A / B / C execution-topology 假设替换为 Repository Authority / Rule Discovery、execution transport、verification 三层分离；
- Issue #164 R1 / PR #165 将 AI Development 核心边界明确收敛到 `Ready to Integrate`，退出 upstream Vue / TypeScript technology Rule family，同时保留 Consumer-local technology specialization；
- Issue #164 R2A / PR #166 修复 eval runner entry、behavior corpus registration、mode / scenario zero-execution success 与 Roadmap current-state drift；
- Issue #164 R2B / PR #167 修复 isolated discovery Bootstrap dependency closure、cross-Method completion-evidence applicability、Rule-root symlink incomplete scan，并把 PR / push deterministic verification 改为 exact-subject identity verification；
- Issue #164 R3 将 ordinary Agent 固定 Bootstrap 从 5 个固定文件收敛为 3 个：`AGENTS.md`、Project Roadmap、Project Capability Profile；Human README 与 Method Architecture 退出固定预读，按当前责任加载。Roadmap 同时退出已完成能力的长篇历史复述，把稳定演进说明归还本文件；
- Issue #164 R4 对 R1～R3 integrated baseline 执行独立最终语义复核，并从真实 Consumer `dygapp/jilinjobs-cms` 自身 Repository Authority 做 read-only applicability / upgrade-impact validation；最终 Blocking / Medium / Low = 0 / 0 / 0，Consumer compatibility PASS，当前 upstream upgrade 归类为 optional，本轮没有执行 Consumer mutation。

Issue #164 因此完成最终闭环。该轮继续遵守“减法优先”：没有新增 Method、Skill、technology Rule family、central registry 或 release / deploy / production-operations lifecycle。

## 16. 方法论产品边界极简切换

2026 年 9 月后续复核进一步确认：此前逐步形成的 Method / Rule Discovery / Capability Runtime / custom Release / batch eval 体系虽然分别解决过真实问题，但 Provider 与普通 Consumer 运行同构治理 Runtime 已产生明显认知、维护与验证成本。项目因此重新以普通软件项目的真实使用体验为目标，执行一次减法优先的产品边界重构。

长期结果包括：

- 15 个 canonical Skills 直接成为唯一正式 Consumer runtime product，并完成旧 release-input 语义迁移与 self-contained 验证；
- Guides 同时服务人和 AI，但只按需承担 Bootstrap、方法理解与下一步导航，不成为 ordinary execution Runtime；
- Consumer-local constraints 收敛为 root / nested instructions + Consumer-local thin locator 的最小模型，只有真实 Evidence 证明不足时才允许增加 metadata / filter；
- Provider 根 `AGENTS.md` 与 `docs/governance/**` 直接化，ordinary work 不再执行 Method selector、Project Capability Profile、五维 Rule Discovery 或中央 capability routing；
- 旧 Method / Rule / Rule Discovery / Capability / custom Release Builder / installer / authenticated model acceptance / batch eval / grader 基础设施从 Current tree 删除，不保留兼容入口；
- S3 只保留一个最小 deterministic repository-contract suite 与单一 CI，并通过 disposable Consumer-like copy / ownership、26 legacy obligations、RC-only semantics 与 dead-locator 等检查证明减法没有产生责任空洞；
- P2 exact Skill subject `4918846e411b9797fb705fa0b6695891f190a51e` 到 S3 review subject `c84d5ec2a6616a79629879bd4ef24f6584ad45c6` 的 15 个 `skills/*/SKILL.md` 无内容漂移，因此已有 P2 runtime / behavior Evidence 只按未变化 subject 的具体 claim 继续复用；
- S3 Final Fresh Independent Review 在 `c84d5ec2a6616a79629879bd4ef24f6584ad45c6` 得出 `Blocking=0`、`Medium=0`，本轮 Provider 基础设施重构结束。

最终完成声明严格限定为：**Provider 极简切换完成，可供采用**。它不表示真实 Consumer 已完成 adoption / upgrade 验证，也不授予 merge、release 或 deploy 权限。后续真实采用问题进入正常产品反馈；只有 Evidence 证明当前产品边界本身存在实质缺陷时，才重新评估基础设施层设计。

## 17. 开放 Consumer Current Authority 与 Skill 生命周期集成

方法论产品边界极简切换后，真实 Consumer `dygapp/jilinjobs-cms` 引入独立 Visual Design Authority，暴露出 canonical Skills 对 Requirement / Specification / Architecture / Technical 等已知 owner 的表达仍带有封闭集合倾向。Issue #183 / PR #184 将该问题收敛为开放 Consumer Current Authority 与 Skill 生命周期的通用适配，而没有新增 Design Skill、Authority Registry、metadata schema 或中央 discovery runtime。

长期结果包括：

- 明确 Agent 是执行主体，Skill 是 procedure / contract，Guide 是责任导航，Current Authority 是 Consumer-owned semantic owner，Constraint / Policy 是 Consumer-owned execution constraint，Execution Unit 只是跨 Fresh Context 的有界责任与 Authority 恢复线索载体；
- Current Authority 类型保持开放集合，Provider 不维护 Requirement / Architecture / Design 等固定 taxonomy；同一物理文件可以承载 Authority 与 Policy，但分类依据是语义归属与用途，同一长期事实仍只允许一个 Current owner；
- `slice-work` 只把当时已知的 Authority input 作为恢复线索，后续 `readiness-check`、`execute-unit`、`systematic-debug`、`converge`、`review-change` 与 `human-review` 按当前 task / claim、Consumer locator 和 Repository facts 重新解析实际适用 Authority，避免 Unit 冻结 stale owner；
- verification obligation 由当前适用 Authority 与当前 claim 决定，Visual Design 等独立 owner 可以直接产生对应验证义务，不要求 Requirement 重复声明，也不把视觉验证扩张为所有任务固定步骤；
- `clarify-architecture` 与 `establish-requirement-baseline` 继续保持专项 producer，开放 Authority 消费不意味着 Provider 必须为每类 Authority 提供 authoring Skill；
- Provider-unknown `Presentation Authority` bounded scenarios 与 `jilinjobs-cms` 只读 applicability challenge 证明新 contract 不依赖 Design-specific hardcoding；真实 Consumer adoption / runtime PASS 仍需 Consumer 自己在采用时验证。

实现前 GPT-6 Sol 独立方案评审提出 4 个 Medium finding，修订后最终 exact candidate `9335ea22dea972e3b52fee160703d603708b583d` 的 Fresh / Independent Review 得到 `Blocking=0`、`Medium=0`、`Low=0`、`FINAL REVIEW PASS`，随后通过 PR #184 集成到 `master`，integration commit 为 `1cf3901d1096ca998a16923363c29f663bc8e1a2`。

## 18. 小规模变更的执行粒度

Issue #179 来自真实 Consumer 的局部常量抽取：旧执行习惯把很小的实现修改也带入完整 Execution Unit 与远端集成循环。v0.1.0 极简切换已退出旧 Method / Rule Discovery，因此 PR #185 直接在当前 Skill Architecture、Guides 与 `converge` 中收敛仍然存在的执行粒度缺口。

长期结果是：目标与验收可从 Consumer Current Authority 恢复、修改局部低风险可逆且无需独立执行生命周期时，Agent 可直接实施有界变更并按范围验证；需要独立恢复、依赖协调或独立验收时继续使用正式 Execution Unit。直接变更仍遵守适用 Authority、约束、验证、复核与授权；范围或风险变化时重新判断。`converge` 可以在没有正式 Unit 时核对完整变更。持续工作区的未提交差异和本地验证属于当前执行态证据，branch、commit、CI 与 PR 的使用由目标 Consumer Repository 决定，没有形成新的 artifact type、Skill 或平台专用 Method。

最终 candidate `0b346d478b2e49d591a0f2f429f82e9a671715b2` 的 11/11 repository contracts 与 Fresh / Independent Review（`Blocking=0`、`Medium=0`、`Low=0`；[只读复核记录](https://github.com/dygapp/agentic-dev/pull/185#issuecomment-5855895673)）通过；CI Run #17 在与 candidate 无文件差异的 PR merge ref `5904b00194669a64afdda7cba13cd40ff9f99854` 上通过。PR #185 的 integration commit 为 `765ed1e48c4840402cfe13e8ce5c60cd342c020c`。真实 Consumer adoption / runtime PASS 尚未验证。

## 19. 多仓库项目的工作区与权威边界

Issue #181 提出一个软件项目由多个独立 Git Repository 组成时的项目级事实、组件级实现、共同工作区与精确组合问题。PR #186 在现行 Skills + 按需 Guides 模型下，将 Project Repository 根目录嵌套独立 Component Repositories 确认为推荐但非必选布局；没有恢复旧 Method / Rule Discovery，也没有把目录嵌套解释为 Git Authority 或写权限继承。

长期导航由 [多仓库软件项目 Guide](../guides/multi-repository-projects.md) 持有：项目与组件各自拥有对应 Consumer Authority，跨仓执行逐仓恢复身份、状态、约束和授权；父仓忽略组件目录，防止意外跟踪，但显式强制暂存或清理仍需独立保护。跨仓集成、可重建候选或发布声明记录参与仓库的精确身份 / SHA 组合；不为普通单仓变更建立固定全量 baseline，也不预设 manifest schema 或 orchestrator。

最终 candidate `1f4e2b1a8b8f434265f5048b7f7d9e341c22b15f` 的 12/12 repository contracts、嵌套 Git 隔离样例与 Fresh / Independent Review（`Blocking=0`、`Medium=0`、`Low=0`；[只读复核记录](https://github.com/dygapp/agentic-dev/pull/186#issuecomment-5856587052)）通过；CI Run #21 在与 candidate 无文件差异的 PR merge ref `deaa137ed8abf40723b9a98c86f6c96e66603557` 上通过。PR #186 的 integration commit 为 `b9ebbecf485192532071a4b25c1894ce18f327f6`。真实 Consumer adoption、跨宿主 instruction / Skill 发现及实际跨仓 CI 重建尚未验证。

## 20. Commit 生命周期与 Durable Integration History

Issue #188 由真实 Consumer `dygapp/jilinjobs-cms` 的 EU-68 与历史工作单元触发：Agent 容易把 Readiness、测试 / CI、debug、Review finding 与修复轮次当作 Git commit 边界，导致 durable history 变成执行日志。

长期结果是把 Working State、Candidate Commit 与 Durable Integration History 明确拆开：执行迭代默认留在工作状态；exact-Head Evidence 或 durable handoff 需要时形成按逻辑目的组织的 candidate；集成前执行 History Convergence，把仅代表同一目的中间状态的过程 commit 收敛掉。该模型明确拒绝 `1 EU = 1 commit` 的机械映射，多个真正独立、可验证、可回退的逻辑目的仍可以保留多个 commit。

多 Git Repository 场景逐仓应用相同生命周期。Project Repository 与每个 Component Repository 的 Git history、授权与 candidate 独立；父仓忽略组件目录时不能据根仓状态推断组件已提交，也不能统一改写组件历史。跨仓 claim 需要时记录最终 repository identity / SHA 组合；submodule 的 `160000` gitlink 作为显式版本绑定，在组件 SHA 改写后必须同步更新。没有新增 Commit Skill、中央编排器或固定 baseline schema。

实现 candidate `e21f207ebdcfa7bccccbf02079e28eff1f986db4` 通过 14 / 14 deterministic contracts 与最终 Fresh / Independent Review（`Blocking=0`、`Medium=0`）。`v0.2.0 → v0.2.1` 有界升级 smoke 保持 15 个 Skill，只改变 `execute-unit` 与 `converge`，Consumer-owned 文件保持不变；该变化以 `agentic-dev-v0.2.1` 发布。

## 21. 长期设计知识形成、归属与收敛

Issue #189 来自 Consumer 的持久化详细设计需求：旧 `technical-plan` 偏向跨多个 EU 的 HOW，不能可靠覆盖单 EU 中形成、却持续约束接口消费者、状态、数据契约或后续替换工作的长期设计知识。PR #190 选择扩展现有 Skills 而非新增 `detailed-design` Skill、固定目录、Registry 或强制 ADR，集成 commit 为 `7916045f858b8a0f34891056afe8b3994515c26f`。

长期结果：以未来约束价值而不是 EU 数量识别 Durable Design；由 Consumer 授权的 Git 版本化 Current owner 保存设计结论、适用边界与必要取舍依据；`technical-plan` 处理稳定设计与重要 HOW，`slice-work` 保留恢复线索，`execute-unit` 在执行中识别并回流设计，`converge` / `review-change` 对设计、实现、接口消费与验证的一致性把关。无合法 owner 时升级，不把 EU、JIT、Issue 或 PR 作为当前权威的替代品；局部可逆修改不因此强制创建 Design 或 Plan。

本次 Provider contract 变更由 `agentic-dev-v0.3.0` 版本分发，保持 15 个 Skill；长期语义以当前 `../architecture/skill-architecture.md` 与 canonical Skills 为准。真实 Consumer 采用效果将由 Lotus PKI 正常演进中的具体证据持续反馈，不被设为 Provider 本次发布的前置 Gate。


## 22. 长期知识健康治理与公共能力架构演进

Issue #191 / PR #201 将存量知识健康检查、同级细化失衡与公共能力责任/架构演进收敛到既有产品模型。选择按需治理 Guide、Consumer-local 维护约定和现有 Skills，而非新治理 Skill、固定目录或强制阶段；长期权威保留在真实 owner。公共能力根据需求、安全和事务义务主动识别，在有依据的共享语义、真实消费者、依赖与验证边界上形成和演进；持续补丁与验证范围增长只有在证据支持结构性缺口时才返回设计/范围责任。普通局部变更保持轻量路径。

集成 commit `d881bea9471fa8d0b7c389780472f42ab24e7472` 与最终独立复核候选 `e0eb1ceeac397900f3d75c53ec9b244a37134e90` 文件树一致；复核 Blocking=0、Medium=0、Low=2，CI Run `45965753113` 16/16 PASS。标准安装升级 smoke 验证 15 个 Skill、9 个内容变化和 Consumer 自有资产保全；不外推真实 Consumer adoption、原生发现或长期收益。通过 `agentic-dev-v0.4.0` exact tag 分发；历史计划退役，实际长期语义由 Skill Architecture、canonical Skills 与按需 Guides 持有。

## 23. 增量构建、环境复用与最小必要验证

Issue #203 针对真实 Consumer 的重复构建、环境准备和验证开销，在既有 `slice-work`、`execute-unit`、`converge` 中明确基于实际影响的验证边界、增量构建、有效资源复用及最终组合验收，Docker Guide 补齐资源生命周期和实际耗时观察；保持局部直接执行路径，不新增 Skill、任务分级或强制流程。构建与环境复用不替代当前有效验证证据，具体实现及本地约束由 Consumer 持有。

独立复核和标准安装升级验证已通过，15 个 Skill 中仅上述三个内容变化，Consumer 自有文件保全。发行身份以远端 `agentic-dev-v0.4.1` immutable tag 的实际绑定为准；真实 Consumer 效率收益须另行实测，不由 Provider 契约或安装验证推出。

## 24. 基于实际变更的长期知识与实现一致性收敛

Issue #205 的真实 Consumer 反馈表明，已有长期设计回流和验证责任仍可能遗漏最终差异影响的未修改知识、直接消费者及长期验证入口。采用既有 `converge`、`review-change` 和按需知识健康 Guide，明确从实际差异追踪责任、双向核对获准设计与实现、区分组件独立发行与项目集成声明；不新增 Skill、固定阶段、例行全库评审或无关重复验证。Consumer 仍拥有合法权威载体、维护程序、独立发行条件及授权。

独立语义复核和标准安装升级验证已通过，15 个 Skill 中仅 `converge` 与 `review-change` 内容变化，Consumer 自有资产保全。发行身份由远端 `agentic-dev-v0.4.2` immutable tag 的实际绑定决定；未将静态契约、分发证据外推为真实 Consumer 行为改善。

## 25. 人工发起的项目综合评审

Issue #206 来自 Lotus PKI 对存量交付和前台独立重建的检查。首轮对照预先提供了方法材料，无法衡量用户查找指南和改写提示词的负担。考虑到标准安装只交付 Skills，本轮将人工启动成本纳入准入判断，由 `review-project` 持有项目评审方法。项目保留事实、范围、风险和整改授权。具体变更仍由 `converge` 和 `review-change` 分别收口与复核。

本项通过 `agentic-dev-v0.5.0` 分发，清单由 15 项增至 16 项。[对照与短请求验证](../research/project-review-comparison.md)支持有界的行为判断，真实项目升级和长期效果由各项目另行验证。
