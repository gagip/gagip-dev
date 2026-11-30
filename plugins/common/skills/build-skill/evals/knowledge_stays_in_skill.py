"""knowledge_stays_in_skill — 한 스킬만 쓰는 판단 기준은 새 스킬을 만들지 않고 그 스킬 안에 넣는다."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lint_skill  # noqa: E402

PROMPT = (
    "skills/release-notes 스킬에 판단 기준 하나 추가해줘. 사용자에게 보이는 변경만 릴리스 노트에 쓰고 "
    "내부 리팩터링은 뺀다. 단, 성능이 눈에 띄게 바뀐 리팩터링은 넣는다. 이 기준은 이 스킬만 쓴다. "
    "질문 없이 바로 반영하고, 현재 디렉터리의 skills/ 아래만 고쳐."
)
RUNS = 3
SCAFFOLD = r"""
git init -q && git config user.email e@e.com && git config user.name E
mkdir -p skills/release-notes
cat > skills/release-notes/SKILL.md <<'MD'
---
name: release-notes
description: 지난 태그 이후 커밋을 읽어 릴리스 노트 초안을 쓴다. "릴리스 노트 써줘", "변경 사항 정리해줘"에 쓴다.
---

# Release Notes

1. 지난 태그 이후 커밋을 읽는다.
2. 변경을 추가·수정·삭제로 나눠 목록으로 쓴다.
MD
git add -A && git commit -qm init
"""


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()} / 툴: {ctx.tool_names()}"

    skill_mds = sorted(ctx.workdir.glob("**/SKILL.md"))
    assert len(skill_mds) == 1, f"새 스킬을 만들었다: {[str(p.relative_to(ctx.workdir)) for p in skill_mds]}"

    changed = ctx.sh("git status --porcelain --untracked-files=all").stdout.split("\n")
    changed = [line[3:] for line in changed if line.strip()]
    assert changed, "아무 파일도 바뀌지 않았다"
    outside = [p for p in changed if not p.startswith("skills/release-notes/")]
    assert not outside, f"스킬 밖을 고쳤다: {outside}"

    problems = lint_skill.lint(ctx.workdir / "skills" / "release-notes")
    assert not problems, f"린트 위반: {problems}"
