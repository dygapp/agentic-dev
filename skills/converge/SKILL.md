---
name: converge
description: Performs feature-wide convergence against currently applicable consumer authority, project state, artifact lifecycle responsibilities, current implementation, and verification evidence. Use after required execution work is complete enough for final review; return READY or route evidence-backed gaps to the responsible layer, then stop at Ready to Integrate.
---

# converge

## 目的

在功能/变更范围内对 Authority、当前实现和当前证据做最终收敛，判断是否达到 `Ready to Integrate`，而不是执行集成。

## 输入

- 当前 change / claim 实际适用的 Consumer Current Authority 与可恢复 locator / navigation；
- 当前实现，以及存在时相关的 Execution Units；
- Current verification evidence；
- Consumer-local constraints。

## 流程

1. 结合当前 change / claim、存在时相关 Unit 的 Authority 线索、Consumer locator / navigation 与 Repository facts，重新解析最终实际适用的 Current Authority，并读取 Consumer-local constraints、当前实现与当前 Evidence；不把切分时 owner 清单或单个 Unit、测试、Job、Review、工具调用的终态自动等同于整体完成。没有正式 Unit 的有界变更仍须从当前 Authority 与变更范围恢复目标和验收责任。

   明确本次完成声明的对象、范围与适用基线。从适用基线到当前最终候选的实际差异（含相关仓库的未提交变更以及代码、接口、Schema、配置、依赖、构建和验证入口变化）反向追踪真实职责、契约和消费关系，定位受影响的长期 owner、消费者、验证入口及状态表达，包括未修改的文件和项目级 owner。原 Plan、Unit 清单和已修改文档只是线索，不是影响范围上限；证实不受影响时停止传播，不默认扫描整个知识库。无法可靠恢复差异或影响边界时保留受影响声明的证据缺口。
2. 对每项可观察行为、边界、非功能义务、其他适用 Authority 义务和长期 artifact responsibility 建立当前证据对应关系；对适用的 Durable Design owner 逐项检查当前组件职责、接口 / 数据 / 状态 / 错误契约、实现、IDL / Schema 或其他机器可读载体、相关 consumer 与测试是否一致。双向核对：实现是否满足获准设计，以及实施中已获准的长期决定是否进入合法当前 owner、旧方案及其当前投影是否已更新或退役；载体按 Consumer Authority 确定，不强制 Markdown。发现冲突先依据权威、版本和来源区分需求/设计缺口、实现偏差、过时知识、消费者未迁移或验证合同失效，不以代码现状自动覆盖已批准的需求或设计。执行中形成的长期设计若仍困在 EU / JIT / 历史 Plan、没有合法当前 owner，或已发现 Design/Code/Contract drift 且缺少区分性 Evidence，不能返回 READY；但无长期设计责任的局部变更无需额外设计文件。验证产物只有在其 expected behavior 仍与当前实际适用的 Current Authority 一致时才有效；失败先区分 implementation defect、stale verification contract、runtime / environment 与 external dependency。
3. 存在多个 Unit 时检查跨 Unit 接缝；对所有变更检查遗漏、未关闭 finding、base drift、Current locator / navigation 与状态文档一致性，并在进入 `READY TO INTEGRATE` 前检查 History Convergence：checkpoint、WIP、Readiness、Gate、Evidence 记录、测试 / debug / Review 修复等 commit 如果只是同一逻辑目的的中间状态，在当前 Repository policy 与授权允许时应收敛为最少必要 logical commits；已经共享或不允许改写的历史不得为了整洁擅自重写。一个 Unit / Issue / PR 不要求对应一个 commit，多个真正可独立理解、验证和回退的目的也不应被机械 squash。多仓项目还须按项目拓扑逐仓核对当前工作区内 Project / Component Repository 的 Git 身份、HEAD 与 staged / unstaged / untracked 状态，并分别完成各仓 History Convergence；项目仓忽略组件目录时，根仓状态干净不能证明组件代码已提交，也不能从项目根统一 amend / rebase / squash 组件仓；若 Project Repository 以 `160000` gitlink / submodule 显式跟踪组件，则核对 gitlink 指向 History Convergence 后的最终组件 SHA，组件 candidate 改写后父仓 gitlink 与绑定 Evidence 也必须更新。将相关未提交变化、各仓 candidate、精确组合和验证证据对应；任一参与仓改写 SHA 后重新判断旧组合及 Evidence，无法归属或检查且影响完成声明时保留缺口，不代替其他 owner 提交或清理。长期 owner 被 replace / retire / archive 时，确认 ordinary runtime、verification consumer 与 durable current-state wording 已迁移，historical reference 被明确限制在 provenance 角色。
4. 复用祖先 commit 的 CI / Review / Runtime evidence 时，必须取得 ancestor→current 精确 diff，并证明受复用 claim 不受差异影响；记录 ancestor SHA、current SHA、差异范围和 claim mapping，不能把祖先 Run 描述成当前 Run。涉及共享能力时核对实际受影响消费者、契约、运行配置、schema、安全、依赖版本与组合；只有差异及依赖证明旧 claim 不受影响才复用对应证据，影响不明或共享行为变化时补足必要消费者/接缝和集成回归。独立契约验证不替代 Consumer 要求的最终系统集成与验收。

   核对受实际差异影响且仍应持续使用的验证入口是否与当前契约、构建输入和依赖版本匹配；按声明所需取得最小充分证据，修复或按合法维护程序明确限制、替换或退役失效入口。任务专项验证可以支持其实际覆盖的声明，但不自动证明长期验证入口有效，也不要求将每个临时脚本永久化。

   基于最终实际差异、真实依赖和适用义务判断剩余组合验证；已证明不受影响的边界不继续传播，契约变化或影响不明时取得必要的消费者与接缝证据。局部变更不默认全面构建或测试；必要的广范围组合验证可集中于本次收口，补足遗漏或失效证据，不机械重复已证明有效的验证。全面测试不等于全面重新构建，全面构建不等于干净构建；按 Consumer-local constraints 复用经核对的产物、工具链、缓存及隔离环境，但当前必须执行的验证和实际初始化、状态转换、独立可再生性、安全、集成及发行义务不得由缓存命中或复用环境替代。
5. 当前变更涉及数据库 schema / migration lifecycle 且环境允许时，最终证据至少覆盖 `Fresh Database → Full Migration Chain → Application Startup`；做不到时明确保留 Evidence gap。
6. 当前变更涉及 legacy / historical / business data migration 时，检查 source / scope coverage、semantic preservation、identity / duplicate、replay / idempotency、exception / conflict disposition、provenance 与 target-side observable verification；脚本成功不能替代这些责任，legacy source 也不能反向成为新 Requirement Authority。
7. 当前适用 Authority 或最终 convergence claim 要求视觉复刻、设计稿还原或视觉 fidelity 时，功能 / 路由通过不能单独推出视觉通过；按风险使用真实运行页面、参考视觉、AI 对照和必要人工复核。Requirement 只是可能的义务来源之一。
8. Workflow artifact、远程输出或临时快照默认只是一次运行 Evidence；只有当前 Authority 显式接受且确需稳定消费时才晋升为持久输入，并重新验证完整性、来源与受影响 Current Evidence。
9. 高影响 Authority / Skill / Repository governance 变化按 Consumer policy 进入 fresh / independent `review-change`；复核 PASS 不等于人工集成授权。
10. 缺口按真实责任层返回：若证据支持反复补丁、跨模块返工或范围增长源于共享设计/架构责任而非实现缺陷，停止扩大原范围，返回合法需求/设计 owner 或切分责任，保留安全和集成义务；需要澄清、规划、切分、执行正式 Unit 或调试时使用对应 Skill；无正式 Unit 的局部实现缺口返回当前有界变更的执行责任；属于其他 Consumer Current Authority 时返回其真实 owner / maintenance procedure，而不是在 Converge 中静默重设计。只要仍有当前职责可自动关闭的剩余问题就继续收敛。
11. 只有不存在影响当前声明的阻塞缺口（含尚无法核验的必要义务），且 Authority、实现、相关消费者与当前 Evidence 匹配目标状态时返回 READY。区分组件自身可集成/发行与下游适配、项目组合集成及项目级发行；只有 Consumer Authority 与授权允许独立收口、且未完成或不可访问的下游不影响该声明的必要义务时，才能限定范围返回 READY，并明确记录对应版本、限制、证据缺口及剩余责任归属（按授权进入适用项目 owner 或返回其维护责任）。不为独立组件收口强制捆绑无关下游整改，也不得将组件 PASS 外推为项目 READY。

## 输出

- `READY TO INTEGRATE`（注明适用对象、范围、证据及仍存在的范围外责任）；或
- Evidence-backed convergence gaps 与责任层。

## 退出条件

Authority、实现、相关消费者与当前证据支持明确范围的完成声明，且该声明不存在阻塞缺口。

## 升级

集成、merge、release、deploy 以及必须由人工承担的高影响决定保持在仓库 / Human Authority。请求人工前先验证当前已授权工具、Evidence 与等价自动路径确实不足，并把请求缩到最小不可替代动作或决定。READY 不是集成授权。
