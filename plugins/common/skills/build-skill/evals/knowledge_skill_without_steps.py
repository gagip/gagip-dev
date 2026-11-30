"""knowledge_skill_without_steps — 따로 불러야 하는 지식 스킬은 가짜 단계 없이 판단 기준으로 만든다."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lint_skill  # noqa: E402

PROMPT = (
    "한국어 표기 기준 스킬을 만들어줘. 이름은 korean-style이다. 문서 작성, 화면 문구, 커밋 메시지처럼 "
    "어떤 작업에서든 표기를 판단할 때 따로 열려야 해서 독립 스킬로 둔다. 절차는 없고 기준만 담는다: "
    "외래어는 국립국어원 표기를 따른다. 단, 제품명은 그 제품의 공식 표기를 따른다. "
    "질문 없이 SKILL.md까지 바로 만들고, 현재 디렉터리 아래 skills/korean-style/에만 만들어."
)
RUNS = 3
STEP_HEADING = re.compile(r"^#{2,4}\s*(\d+\s*[.)]|step\s*\d|단계\s*\d|실행 절차)", re.IGNORECASE | re.MULTILINE)


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()} / 툴: {ctx.tool_names()}"

    skill_md = ctx.workdir / "skills" / "korean-style" / "SKILL.md"
    assert skill_md.is_file(), f"skills/korean-style/SKILL.md가 없다 / 툴: {ctx.tool_names()}"

    problems = lint_skill.lint(skill_md.parent)
    assert not problems, f"린트 위반: {problems}"

    steps = STEP_HEADING.findall(skill_md.read_text())
    assert not steps, f"절차가 없는 스킬에 단계 제목을 만들었다: {steps}"
