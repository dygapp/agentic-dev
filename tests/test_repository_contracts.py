from __future__ import annotations

import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OBLIGATIONS = ROOT / "tests" / "fixtures" / "legacy-consumer-obligations.json"
AUTHORITY_EXTENSION = ROOT / "tests" / "fixtures" / "consumer-authority-extension.json"
DESIGN_LIFECYCLE = ROOT / "tests" / "fixtures" / "durable-design-lifecycle.json"

EXPECTED_SKILLS = {"activate-model-collaboration", "clarify-architecture", "clarify-intent", "converge", "establish-requirement-baseline", "execute-unit", "external-operation", "github-actions-verification", "human-review", "readiness-check", "review-change", "review-project", "slice-work", "specify", "systematic-debug", "technical-plan"}
RETIRED_PATHS = (
    "docs/methods",
    "docs/rules",
    "docs/project/project-capability-profile.md",
    "docs/project/distribution-rebuild-specification.md",
    "docs/architecture/consumer-architecture.md",
    "docs/architecture/data-migration-architecture.md",
    "docs/architecture/engineering-capability-architecture.md",
    "docs/architecture/human-review-architecture.md",
    "docs/architecture/method-architecture.md",
    "docs/architecture/model-collaboration-architecture.md",
    "docs/architecture/project-knowledge-architecture.md",
    "docs/architecture/release-architecture.md",
    "docs/architecture/requirement-authority-architecture.md",
    "docs/architecture/rule-architecture.md",
    "docs/architecture/rule-discovery-architecture.md",
    "tools/rule-discovery",
    "tools/release-build",
    "tools/distribution-audit",
    "tools/runtime-acceptance",
    "evals",
    ".github/workflows/rule-discovery.yml",
    ".github/workflows/release-build.yml",
    ".github/workflows/runtime-acceptance.yml",
)
RETIRED_LOCATORS = (
    "docs/methods/",
    "docs/rules/",
    "docs/architecture/consumer-architecture.md",
    "docs/architecture/data-migration-architecture.md",
    "docs/architecture/engineering-capability-architecture.md",
    "docs/architecture/human-review-architecture.md",
    "docs/architecture/method-architecture.md",
    "docs/architecture/model-collaboration-architecture.md",
    "docs/architecture/project-knowledge-architecture.md",
    "docs/architecture/release-architecture.md",
    "docs/architecture/requirement-authority-architecture.md",
    "docs/architecture/rule-architecture.md",
    "docs/architecture/rule-discovery-architecture.md",
    "project-capability-profile",
    "tools/rule-discovery",
    "tools/release-build",
    "evals/run_codex",
    "authenticated_model_acceptance",
)

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def frontmatter_keys(text: str) -> set[str]:
    if not text.startswith("---\n"):
        raise AssertionError("SKILL.md missing frontmatter")
    _, block, _ = text.split("---\n", 2)
    return {line.split(":", 1)[0].strip() for line in block.splitlines() if line.strip() and not line.startswith(" ")}

class RepositoryContractsTests(unittest.TestCase):
    def test_canonical_skill_inventory_and_frontmatter(self):
        actual = {p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()}
        self.assertEqual(EXPECTED_SKILLS, actual)
        for name in sorted(actual):
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertEqual({"name", "description"}, frontmatter_keys(text), name)
        inventory = (SKILLS / "README.md").read_text(encoding="utf-8")
        listed = {line.split("`")[1] for line in inventory.splitlines() if line.startswith("- `")}
        self.assertEqual(actual, listed)

    def test_skills_do_not_depend_on_provider_runtime_docs(self):
        forbidden = ("docs/methods/", "docs/rules/", "docs/architecture/", "project-capability-profile", "rule-discovery", "release-build")
        for path in SKILLS.glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, f"{path}: {token}")

    def test_runtime_skills_do_not_embed_provider_identity_or_governance(self):
        forbidden = ("agentic-dev", "docs/governance/", "docs/project/")
        for path in SKILLS.glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, f"{path}: {token}")

    def test_retired_runtime_paths_are_absent(self):
        for relative in RETIRED_PATHS:
            self.assertFalse((ROOT / relative).exists(), relative)

    def test_active_entrypoints_have_no_retired_locators(self):
        paths = [ROOT / "AGENTS.md", ROOT / "README.md", ROOT / "docs/project/README.md", ROOT / "docs/project/project-charter.md", ROOT / "docs/architecture/README.md", ROOT / "docs/architecture/skill-architecture.md", ROOT / "skills/README.md"]
        paths += sorted((ROOT / "docs/guides").glob("*.md"))
        paths += sorted((ROOT / "docs/governance").glob("*.md"))
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for locator in RETIRED_LOCATORS:
                self.assertNotIn(locator, text, f"{path}: {locator}")

    def test_consumer_install_smoke_preserves_owned_files(self):
        with tempfile.TemporaryDirectory() as temp:
            consumer = Path(temp)
            (consumer / "docs/constraints").mkdir(parents=True)
            agents = consumer / "AGENTS.md"
            policy = consumer / "docs/constraints/policy.md"
            agents.write_text("# Consumer Authority\n", encoding="utf-8")
            policy.write_text("# Consumer Policy\n", encoding="utf-8")
            before = {agents: sha256(agents), policy: sha256(policy)}
            target = consumer / ".agents/skills"
            target.mkdir(parents=True)
            for name in sorted(EXPECTED_SKILLS):
                shutil.copytree(SKILLS / name, target / name, dirs_exist_ok=True)
                shutil.copytree(SKILLS / name, target / name, dirs_exist_ok=True)
            self.assertEqual(EXPECTED_SKILLS, {p.name for p in target.iterdir() if (p / "SKILL.md").is_file()})
            self.assertEqual(before, {agents: sha256(agents), policy: sha256(policy)})

    def test_legacy_obligations_have_current_owners(self):
        obligations = json.loads(OBLIGATIONS.read_text(encoding="utf-8"))["obligations"]
        self.assertEqual([f"GF-{i:02d}" for i in range(1, 27)], [item["id"] for item in obligations])
        for item in obligations:
            kind = item["owner_kind"]
            self.assertIn(kind, {"consumer-local", "files", "all-skills-escalation", "repository-contract"})
            if kind in {"files", "repository-contract"}:
                self.assertTrue(item["owners"], item["id"])
                for relative in item["owners"]:
                    self.assertTrue((ROOT / relative).exists(), f"{item['id']}: {relative}")
        for path in SKILLS.glob("*/SKILL.md"):
            self.assertIn("## 升级", path.read_text(encoding="utf-8"), str(path))

    def test_active_markdown_links_resolve(self):
        import re

        paths = [ROOT / "README.md", ROOT / "docs/project/README.md",
                 ROOT / "docs/architecture/README.md", ROOT / "skills/README.md"]
        paths += sorted((ROOT / "docs/guides").glob("*.md"))
        paths += sorted((ROOT / "docs/governance").glob("*.md"))
        pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for path in paths:
            for target in pattern.findall(path.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                relative = target.split("#", 1)[0]
                if relative:
                    self.assertTrue((path.parent / relative).resolve().exists(), f"{path}: {target}")

    def test_rc_only_semantics_remain_in_canonical_skills(self):
        collaboration = (SKILLS / "activate-model-collaboration/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Primary execution context", collaboration)
        self.assertIn("Runtime Under Test", collaboration)
        self.assertIn("single-agent fallback", collaboration)
        execute = (SKILLS / "execute-unit/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("只要仍可在当前授权内自动关闭就继续", execute)
        converge = (SKILLS / "converge/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("ancestor→current 精确 diff", converge)

    def test_commit_lifecycle_and_nested_history_convergence_are_durable(self):
        guide = (ROOT / "docs/guides/git-commit-conventions.md").read_text(encoding="utf-8")
        multi = (ROOT / "docs/guides/multi-repository-projects.md").read_text(encoding="utf-8")
        governance = (ROOT / "docs/governance/git-conventions.md").read_text(encoding="utf-8")
        execute = (SKILLS / "execute-unit/SKILL.md").read_text(encoding="utf-8")
        converge = (SKILLS / "converge/SKILL.md").read_text(encoding="utf-8")

        for token in ("Working State", "Candidate Commit", "History Convergence"):
            self.assertIn(token, guide)
        self.assertIn("不因为某个步骤进入终态就机械创建 commit", guide)
        self.assertIn("不因执行步骤进入终态就机械创建 commit", execute)
        self.assertIn("最少必要 logical commits", governance)
        self.assertIn("分别经历 Working State → Candidate Commit → Durable Integration History", multi)
        self.assertIn("不得从 Project Repository 对被忽略的组件仓执行统一 squash / rebase / amend", multi)
        self.assertIn("父仓 `160000` gitlink 本身就是显式版本绑定", multi)
        self.assertIn("分别完成各仓 History Convergence", converge)
        self.assertIn("不能从项目根统一 amend / rebase / squash 组件仓", converge)
        self.assertIn("核对 gitlink 指向 History Convergence 后的最终组件 SHA", converge)
        self.assertIn("一个 Unit / Issue / PR 不要求对应一个 commit", converge)

    def test_open_consumer_authority_contract_has_bounded_fixture(self):
        fixture = json.loads(AUTHORITY_EXTENSION.read_text(encoding="utf-8"))
        self.assertEqual("test-only bounded scenarios; not a Provider runtime schema", fixture["fixture_role"])
        self.assertEqual("Presentation Authority", fixture["unknown_authority_name"])

        scenario_ids = [item["id"] for item in fixture["scenarios"]]
        self.assertEqual(
            [
                "related-task-loads-current-owner",
                "unrelated-task-does-not-load-owner",
                "post-slice-owner-drift-is-reresolved",
                "broken-locator-blocks-affected-claim",
                "authority-violation-rejects-functional-pass",
                "human-feedback-writes-back-unknown-owner",
            ],
            scenario_ids,
        )

        skills_text = "\n".join(path.read_text(encoding="utf-8") for path in sorted(SKILLS.glob("*/SKILL.md")))
        self.assertNotIn(fixture["unknown_authority_name"], skills_text)

        scenarios = {item["id"]: item for item in fixture["scenarios"]}
        related = scenarios["related-task-loads-current-owner"]
        self.assertNotEqual(related["unit_authority_hints"], related["expected"]["loaded_authority"])
        self.assertEqual(["docs/presentation-v2.md"], related["expected"]["loaded_authority"])

        unrelated = scenarios["unrelated-task-does-not-load-owner"]
        self.assertEqual([], unrelated["expected"]["loaded_authority"])
        self.assertEqual("VERIFIED_NO_MATCH", unrelated["expected"]["decision"])

        drift = scenarios["post-slice-owner-drift-is-reresolved"]
        self.assertNotEqual(drift["unit_authority_hints"], drift["expected"]["loaded_authority"])
        self.assertEqual(["docs/presentation-v3.md"], drift["expected"]["loaded_authority"])

        broken = scenarios["broken-locator-blocks-affected-claim"]
        self.assertEqual("BLOCK_AFFECTED_CLAIM", broken["expected"]["decision"])
        self.assertFalse(broken["expected"]["repository_wide_block"])

        violation = scenarios["authority-violation-rejects-functional-pass"]
        self.assertEqual("PASS", violation["functional_tests"])
        self.assertEqual("NOT_READY", violation["expected"]["decision"])

        writeback = scenarios["human-feedback-writes-back-unknown-owner"]
        self.assertEqual(
            writeback["current_locator"]["public-ui"],
            writeback["expected"]["writeback_target"],
        )

    def test_open_authority_structural_invariants(self):
        architecture = (ROOT / "docs/architecture/skill-architecture.md").read_text(encoding="utf-8")
        self.assertIn("不由 Provider 维护固定枚举", architecture)
        self.assertIn("Authority inputs` 是恢复线索", architecture)
        self.assertIn("只 fail closed 受影响的执行或结论", architecture)

        execute = (SKILLS / "execute-unit/SKILL.md").read_text(encoding="utf-8")
        converge = (SKILLS / "converge/SKILL.md").read_text(encoding="utf-8")
        review = (SKILLS / "review-change/SKILL.md").read_text(encoding="utf-8")
        for text in (execute, converge, review):
            self.assertNotIn("Requirement 明确要求视觉", text)
            self.assertIn("Requirement 只是可能的义务来源之一", text)

    def test_durable_design_lifecycle_contract_has_positive_and_negative_scenarios(self):
        fixture = json.loads(DESIGN_LIFECYCLE.read_text(encoding="utf-8"))
        self.assertIn("test-only", fixture["fixture_role"])
        scenarios = {item["id"]: item for item in fixture["scenarios"]}
        self.assertEqual(
            {
                "single-unit-stable-interface",
                "cross-unit-existing-design-no-new-plan",
                "execution-discovers-durable-design",
                "replace-implementation-keep-logical-contract",
                "local-reversible-fix",
                "no-authorized-owner",
                "design-code-contract-drift",
                "retired-owner-still-current-locator",
            },
            set(scenarios),
        )
        self.assertEqual("PERSIST_TO_LEGITIMATE_OWNER", scenarios["single-unit-stable-interface"]["expected"])
        self.assertEqual("NO_DESIGN_ARTIFACT_OR_UNIT_REQUIRED", scenarios["local-reversible-fix"]["expected"])
        self.assertEqual("BLOCK_AFFECTED_CLAIM_ESCALATE", scenarios["no-authorized-owner"]["expected"])
        self.assertEqual("NOT_READY", scenarios["design-code-contract-drift"]["expected"])
        self.assertEqual("NOT_READY", scenarios["retired-owner-still-current-locator"]["expected"])

        architecture = (ROOT / "docs/architecture/skill-architecture.md").read_text(encoding="utf-8")
        plan = (SKILLS / "technical-plan/SKILL.md").read_text(encoding="utf-8")
        execute = (SKILLS / "execute-unit/SKILL.md").read_text(encoding="utf-8")
        converge = (SKILLS / "converge/SKILL.md").read_text(encoding="utf-8")
        review = (SKILLS / "review-change/SKILL.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/guides/design-knowledge.md").read_text(encoding="utf-8")

        self.assertIn("是否跨多个 Execution Unit 不是长期价值的判据", plan)
        self.assertIn("Consumer Repository Authority 请求确立 / 授权 owner", plan)
        self.assertIn("临时 JIT", guide)
        self.assertIn("即使决定只来自一个 EU", guide)
        self.assertIn("Durable Design", architecture)
        self.assertIn("owner 尚不存在", execute)
        self.assertIn("不能返回 READY", converge)
        self.assertIn("设计与代码漂移", review)
        self.assertNotIn("必须跨多个 Execution Unit 需要稳定的 HOW", (ROOT / "docs/guides/feature-development.md").read_text(encoding="utf-8"))

    def test_incremental_execution_preserves_verification_obligations(self):
        # Static contract anchors, not a behavioral or timing benchmark.
        slicing = (SKILLS / "slice-work/SKILL.md").read_text(encoding="utf-8")
        execute = (SKILLS / "execute-unit/SKILL.md").read_text(encoding="utf-8")
        converge = (SKILLS / "converge/SKILL.md").read_text(encoding="utf-8")
        docker = (ROOT / "docs/guides/docker-automated-verification.md").read_text(encoding="utf-8")
        navigation = (ROOT / "docs/guides/choosing-next-step.md").read_text(encoding="utf-8")

        for token in (
            "能证明下游不受影响时停止传播",
            "不推迟当前 Unit 自身 Completion Conditions 所需的验证",
            "不为每个 Unit 设置例行全量构建、测试、打包或环境重建",
        ):
            self.assertIn(token, slicing)
        for token in (
            "默认增量构建和定向测试",
            "无法确认有效的产物不得直接复用",
            "工具链、基础设施、测试数据基线和单次测试状态",
            "构建或环境复用不是验证证据复用",
            "Fresh Database → Full Migration Chain → Application Startup",
        ):
            self.assertIn(token, execute)
        for token in (
            "局部变更不默认全面构建或测试",
            "全面构建不等于干净构建",
            "祖先 Run 描述成当前 Run",
            "独立契约验证不替代 Consumer 要求的最终系统集成与验收",
            "不得由缓存命中或复用环境替代",
        ):
            self.assertIn(token, converge)
        self.assertIn("单次测试的可写状态", docker)
        self.assertIn("环境和数据准备、构建、测试及任务总耗时", docker)
        self.assertIn("不为了复用而创建 Unit", navigation)

    def test_webcodex_codex_cli_boundary_is_durable(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("WebCodex Runner **不得直接或间接启动 `codex-cli`**", agents)
        for workflow in (ROOT / ".github/workflows").glob("*.yml"):
            text = workflow.read_text(encoding="utf-8")
            self.assertNotIn("codex exec", text)
            self.assertNotIn("codex app-server", text)

    def test_durable_authority_and_design_rationale_are_git_owned(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        governance = (ROOT / "docs/governance/documentation-authority.md").read_text(encoding="utf-8")
        evolution_plan = (ROOT / "docs/project/post-v0.1.0-consumer-feedback-evolution-plan.md").read_text(encoding="utf-8")
        architecture = (ROOT / "docs/architecture/skill-architecture.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/guides/design-knowledge.md").read_text(encoding="utf-8")
        plan_skill = (SKILLS / "technical-plan/SKILL.md").read_text(encoding="utf-8")
        clarify_skill = (SKILLS / "clarify-architecture/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("本 Git Repository 中的版本化文件", agents)
        self.assertIn("Git Repository 的版本化内容必须足以独立恢复", governance)
        self.assertIn("不能成为长期权威事实或关键设计取舍的唯一来源", governance)
        self.assertIn("在集成前进入 Git 版本化的真实 owner", evolution_plan)
        self.assertIn("不读取 Issue / PR 讨论正文时", evolution_plan)
        self.assertIn("设计责任边界的长期取舍依据", architecture)
        self.assertIn("单独新增 `detailed-design` Skill", architecture)
        self.assertIn("Issue / PR / 聊天不应成为", guide)
        self.assertIn("不能仅保存在 Issue / PR / 聊天中", plan_skill)
        self.assertIn("额外形成 / 更新 ADR", clarify_skill)
        self.assertFalse((ROOT / "docs/architecture/adr-0001-durable-design-ownership.md").exists())

if __name__ == "__main__":
    unittest.main()
