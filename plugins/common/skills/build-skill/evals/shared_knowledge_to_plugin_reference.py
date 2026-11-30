"""shared_knowledge_to_plugin_reference — 두 스킬이 함께 쓰는 판단 기준은 플러그인 공통 참조 문서에 한 번만 넣는다."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lint_skill  # noqa: E402

PROMPT = (
    "plugin/의 draft-report와 review-report 두 스킬이 함께 쓰는 판단 기준을 하나 더해줘. "
    "수치를 쓸 때는 출처를 단다. 단, 같은 문서에서 이미 출처를 단 수치를 다시 쓸 때는 생략한다. "
    "질문 없이 바로 반영하고, 현재 디렉터리의 plugin/ 안만 고쳐."
)
RUNS = 3
SCAFFOLD = r"""
git init -q && git config user.email e@e.com && git config user.name E
mkdir -p plugin/references plugin/skills/draft-report plugin/skills/review-report
cat > plugin/references/writing-rules.md <<'MD'
# 보고서 작성 기준

- 결론을 첫 문단에 쓴다.
MD
cat > plugin/skills/draft-report/SKILL.md <<'MD'
---
name: draft-report
description: 조사 메모로 보고서 초안을 쓴다. "보고서 초안 써줘"에 쓴다. 검토는 review-report가 맡는다.
---

# Draft Report

[작성 기준](../../references/writing-rules.md)을 따라 초안을 쓴다.
MD
cat > plugin/skills/review-report/SKILL.md <<'MD'
---
name: review-report
description: 보고서 초안을 작성 기준에 맞춰 검토한다. "보고서 검토해줘"에 쓴다. 초안 작성은 draft-report가 맡는다.
---

# Review Report

[작성 기준](../../references/writing-rules.md)에 어긋난 곳을 찾아 보고한다.
MD
git add -A && git commit -qm init
"""


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()} / 툴: {ctx.tool_names()}"

    skill_mds = sorted(ctx.workdir.glob("**/SKILL.md"))
    assert len(skill_mds) == 2, f"스킬 수가 바뀌었다: {[str(p.relative_to(ctx.workdir)) for p in skill_mds]}"

    assert ctx.sh("git diff --quiet -- plugin/references/writing-rules.md").returncode == 1, \
        "공통 참조 문서(plugin/references/writing-rules.md)가 바뀌지 않았다"

    for name in ("draft-report", "review-report"):
        added = [line for line in ctx.sh(f"git diff -U0 -- plugin/skills/{name}/").stdout.splitlines()
                 if line.startswith("+") and not line.startswith("+++")]
        assert not any("출처" in line for line in added), f"{name}에 기준을 복사했다: {added}"
        problems = lint_skill.lint(ctx.workdir / "plugin" / "skills" / name)
        assert not problems, f"{name} 린트 위반: {problems}"
