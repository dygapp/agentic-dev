---
name: execute-unit
description: Implements and verifies exactly one ready execution unit in minimal fresh context using current repository evidence. Use when a single unit is ready to execute; discover repository-specific verification, route unexpected failures through systematic-debug, and stop after evidence supports or fails the unit completion condition.
---

# execute-unit

## 目的

在 Fresh Context 中只实现一个 Ready Execution Unit，并取得与该 Unit Completion Conditions 匹配的当前验证证据。

## 输入

- One Ready Execution Unit；
- Unit 中已有 Authority 恢复线索，以及按当前 task / claim 与 Consumer locator 重新解析的直接 Current Authority；
- 当前代码与测试状态；
- Consumer-local constraints。

## 流程

1. 重新读取 Unit、Consumer-local constraints 与当前仓库事实；结合 Unit 线索、当前 task / claim 和 Consumer locator / navigation 重新解析当前责任实际适用的直接 Current Authority，确认没有使 readiness 失效的 owner / locator / semantic drift。Unit 未列出某个 owner 不能成为忽略当前适用 Authority 的理由。
2. 形成临时 JIT Execution Plan，只包含本 Unit 的精确施工与验证步骤；最终差异中的每个有意义变化都必须能追溯到当前 Unit、验证责任或必要清理。按实际变更及真实依赖分别判断构建、环境与验证范围，逐层核对外部契约（含可观察行为、错误、数据、安全、生命周期及适用质量属性）；有证据证明未受影响的边界停止传播，变化或影响不明时补足相应验证。默认增量构建和定向测试；按 Consumer-local constraints 复用有效构建产物、依赖缓存、工具链及隔离测试环境，不因新 Unit 或 Fresh Context 例行从零准备。
3. 按当前仓库既有模式实施最低必要复杂度，不顺带处理其他 Unit。实施或调试时出现新 HOW，先区分局部、可逆且不约束未来消费者的施工细节，与会长期约束接口、组件、关键不变量、安全、替换或验证的设计候选：前者可留在代码 / JIT，后者须在当前授权与 Consumer owner procedure 下更新合法 Design Authority，或返回 `technical-plan` / `clarify-architecture` / Requirement owner 解决阻塞；owner 尚不存在且无法按本地 Authority 合法建立时不得静默以 EU、JIT Plan 或代码代替长期事实。实现、测试、Readiness / Gate 状态、debug、修复和重测默认属于当前 Working State，不因执行步骤进入终态就机械创建 commit。当前 claim 确需 exact-Head Evidence 或 durable handoff 时，按 Consumer-local Git policy 以逻辑目的形成 Candidate Commit；候选尚未共享且本仓授权允许时，同一逻辑目的的后续修复可以收敛回 candidate，任何 SHA 改写后旧 exact-Head Evidence 都必须重新判断。多 Git Repository Unit 逐仓恢复 Git identity、policy 与授权，分别形成 candidate，不从项目根统一提交或改写组件仓历史。集合型数据访问必须匹配真实消费边界；不得默认全量读取持续增长集合，也不得用固定小上限静默截断正确结果。

   复用产物前核对实际源码、依赖、构建定义、配置、工具链、平台及其他会影响输出的输入和产物完整性；按实际输入变化失效的范围增量重建；无法确认有效的产物不得直接复用，先验证或重新生成。全面构建仍可利用有效增量机制，仅在增量机制无法可靠处理失效、排查问题或验证目标（含可再生性、评审、发行契约）确需时执行相应范围的干净构建。环境复用须核对身份、健康、配置、授权与隔离，区分工具链、基础设施、测试数据基线和单次测试状态；按目标隔离、重置或重新建立可写状态，保留真实状态转换，不以快照掩盖初始化、权限、恢复或生命周期缺陷。不得未经授权触碰共享、人工或生产资源。
4. 当前 Unit 涉及 legacy / historical / business data migration 时，明确 source role、semantic preservation、identity / duplicate、replay / idempotency、exception / conflict disposition 与 provenance；legacy source 不反向成为新的 Requirement Authority。数据库 schema / initialization migration 仍按数据库迁移责任单独验证。
5. 从外部站点、接口、附件或其他仓库取得二进制 / 媒体资源时，在版本化或交给运行时消费前验证真实内容签名 / 类型和必要可解析属性；转换后重新验证，不用改扩展名掩盖格式错误。
6. 对预期 TDD 失败按计划推进；意外失败进入 `systematic-debug`，不得猜测绕过。验证失败先区分 implementation defect、stale verification contract、runtime / environment、external dependency 与共享设计/架构或范围缺口，不因旧测试存在就让实现迎合失效断言。反复修改同一规则、跨模块返工、退出条件持续失败、schema 扩张或混合夹具是调查信号，不是根因；证据支持结构性缺口时停止扩展，冻结原目标，按 `systematic-debug` 返回实际设计或需求责任，不继续追加补丁。
7. 运行与 Completion Conditions、当前适用 Authority（含当前有效 Design / interface contract）和本 Unit claim 对应的验证。涉及长期 Design owner 更新时，核对代码、机器可读契约、测试与相关消费者的一致性，不以实现可编译或主路径通过代替设计符合性。共享能力的验证按当前契约与实际依赖、消费者和接缝选择最小充分范围；未变契约只有在精确差异、配置、依赖及消费者证明旧 claim 不受影响时才可复用证据，变化或影响不明时补充相应验证，不以替身或无关全链通过替代真实义务。任何质量属性只要由适用 Authority 或当前 claim 提出可验证义务，就必须选择能区分该义务是否成立的 Evidence。涉及数据库 schema / migration lifecycle 且环境允许取得完整初始化证据时，至少覆盖一次 `Fresh Database → Full Migration Chain → Application Startup`；无法取得时明确保留 Evidence gap。构建或环境复用不是验证证据复用，缓存命中不证明本轮仍需运行的测试通过。Unit 自身义务必须取得当前适用证据，约定在收口执行的剩余组合验证明确保留，不提前声明整体通过。
8. 当前适用 Authority 或本 Unit claim 要求视觉复刻、设计稿还原或其他 visual fidelity 时，功能 / 路由测试不能单独证明视觉通过；按当前风险取得真实页面、参考视觉、AI 对照和必要人工复核。Requirement 只是可能的义务来源之一。
9. 每个测试、构建、工具调用、修复或异步步骤进入终态后重新计算本 Unit 的剩余责任；只要仍可在当前授权内自动关闭就继续，直到全部 Completion Conditions 有匹配的当前证据或出现真实 blocker。
10. 停在 Unit 完成边界，不自动合并、发布、部署或启动下一 Unit。

## 输出

- Unit implementation；
- Current verification evidence；
- Completion result / blocker。

## 退出条件

当前证据支持全部 Unit Completion Conditions，或已准确识别无法在本 Unit 内关闭的 blocker。

## 升级

适用 Current Authority 缺口、无法可靠判断且影响当前 claim 的 Authority applicability / locator、未授权长期语义改变、不可逆外部操作或权限阻塞按责任层升级。请求人工前先检查当前已授权工具、Repository / CI / 日志 /文件中的可恢复 Evidence 与等价自动路径；只有不可替代的人类决定、权限或环境事实才升级，并把请求缩到最小必要动作。
