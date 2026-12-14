---
id: guide:choosing-next-step
type: guide
status: active
---

# 根据项目当前状态选择下一步

当用户问“下一步具体做什么”时，AI 不应从 Skill 清单随机挑选，也不应只凭一般软件工程经验生成一份大而全计划。

判断应来自：

```text
Consumer 当前项目事实
+
本 Guide 的方法导航
→ 当前最主要阻塞责任
→ 直接实施或对应 Skill / Guide
```

本 Guide 不是状态机，也不拥有项目当前状态。

## 1. 先恢复 Consumer 当前事实

至少读取当前任务真正需要的：

- 根 `AGENTS.md`；
- Project / Requirement / Architecture 的稳定入口；
- current work / Roadmap；
- 当前已有 Specification / plan / execution unit / findings；
- installed Skills；
- 当前任务适用的 Consumer-local constraints。

历史聊天、旧计划、模型记忆和 upstream Guide 都不能替代这些项目事实。

## 2. 找最靠前的真实阻塞

优先解决会让下游工作建立在猜测上的缺口，而不是选择“看起来最有产出”的动作。

| 当前事实 | 建议下一责任 |
|---|---|
| Repository 还没有建立 | [`bootstrap-new-project.md`](bootstrap-new-project.md) |
| Existing Repository 尚未安装 `agentic-dev` Skills | [`adopting-agentic-dev.md`](adopting-agentic-dev.md) |
| Requirement Authority 分散、冲突、owner 不清，多个 Feature 被同一需求缺口阻塞，或显式梳理公共能力需求 | `establish-requirement-baseline` |
| 多个当前 / 预期 Feature 的长期结构问题已阻塞下游或有明确延后代价 | `clarify-architecture` |
| 当前 Feature 目标 / Scope / 用户可见行为 / Acceptance 仍有高影响产品歧义 | `clarify-intent` |
| 当前工作需要新的 WHAT / WHY / Acceptance 决定，且尚无稳定 Specification | `specify` |
| 存在必须收敛的 HOW 或有长期约束价值的 Design（包括单个 Unit 产生的稳定接口） | `technical-plan` |
| 目标和验收已明确，修改局部、低风险、可逆，且无需独立执行生命周期 | Agent 直接完成有界变更并按范围验证；不为形式完整而创建 Unit |
| Specification 已 Ready，或公共能力已有同等明确的需求/设计及验收契约，需要形成可独立执行的工作单元 | `slice-work` |
| 已有目标 Execution Unit，但不确定是否真的可执行 | `readiness-check` |
| Execution Unit 已 Ready | `execute-unit` |
| 出现 unexpected failure / defect | `systematic-debug` |
| 当前变更的实施基本完成，需要判断整体是否真的 Ready | `converge`；存在多个 Unit 时还须检查接缝 |
| 当前责任需要安全修改 GitHub / 外部 API / review environment / shared state | `external-operation` |
| GitHub Actions 本身是关键验证路径 | `github-actions-verification` |
| 需要产品 / 业务 / 架构 / 工程责任人集中理解和确认 | `human-review` |
| 显式评估或继续架构演进 | [长期设计知识](design-knowledge.md#7-公共能力与持续架构演进)；按实际问题返回需求、架构、设计或有界实施责任 |
| 显式检查存量长期知识健康（包括没有拟集成 diff 的情况） | [`document-governance.md`](document-governance.md) 与 Consumer-local 维护约定；按发现选择实际责任 |
| 项目希望启用多 Agent / 多模型协作 | `activate-model-collaboration` |

一个项目可以同时存在多个问题，但一次回答应指出当前最主要的 1 个下一责任，以及为什么它优先。

## 3. 不要把所有步骤都变成当前计划

例如当前 Requirement Baseline 尚未成立时，不需要同时制定：

```text
完整 Architecture
→ 全部 Feature Specification
→ 所有 Execution Units
→ CI / deploy
```

此时更合适的是：

```text
当前主要缺口：Requirement Baseline
下一责任：establish-requirement-baseline
完成后重新判断 Architecture / Feature readiness
```

方法论通过反复“读取当前事实 → 选择下一责任”推进，而不是一次冻结整个未来状态机。

## 4. 三类常见项目状态

### Requirement 还没有稳定下来

迹象：

- 原始材料很多，但没有唯一 owner；
- 同一业务规则多个文档冲突；
- 多个 Feature 都在重复询问相同业务事实；
- Fresh Context 无法判断当前产品事实。

下一步通常是 `establish-requirement-baseline`，而不是逐 Feature 编码。

### Requirement 足够，但存在有据的系统性架构问题

迹象：

- 多个 Feature 都依赖同一共享 contract / core data / integration / deployment boundary；
- 这是长期、高成本难逆问题；
- 不解决会迫使每个 Feature 各自猜一遍，或已有依据表明延后会带来显著返工、难逆结构。

下一步通常是 `clarify-architecture`。

### Requirement / Architecture 已足够

如果当前已有明确 Feature，且工作需要独立执行生命周期，可以进入：

```text
clarify-intent
→ specify
→ technical-plan?（按需）
→ slice-work
→ readiness-check
→ execute-unit
→ converge
```

这不是强制固定流程。当前 Authority 已能确定目标与验收的局部可逆变更，可以直接实施并按范围验证；若发现语义、风险或依赖扩大，再重新判断应返回哪个 owner 或是否需要 Unit。每个 Skill 自己定义 Trigger 和 Exit。局部直接变更同样依据实际影响选择增量构建、有效资源复用及定向验证，不为了复用而创建 Unit；必要的广范围验收按项目约定收口。使用本地 Docker 时，可按需参考[本地 Docker 自动化验证](docker-automated-verification.md)。

## 5. 输出“下一步建议”时至少说明

建议包含：

- 当前观察到的项目状态；
- 当前最主要缺口；
- 下一责任 / Skill；
- 支持该判断的 Consumer-local facts；
- 为什么不是另一个常见责任；
- 当前不需要提前做什么；
- 哪些条件满足后需要重新判断。

不需要把整个 Guide 或所有 Skill 重新解释一遍。

## 6. Guide 与 Skill 的边界

本 Guide 只负责“选下一类工作”。有界变更无需为了调用 Skill 虚构 Unit；当前项目适用的 Authority、约束与验证责任仍然有效。

一旦选定 `execute-unit`、`specify`、`clarify-architecture` 等责任，就读取 installed Skill 的 `SKILL.md` 执行，不继续用本 Guide 维护第二套 procedure。
