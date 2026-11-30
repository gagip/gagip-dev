"""audits_ai_tone — 문서 톤 점검 요청에 AI 티 관점 검증자를 띄우고, 그 프롬프트에 ai-tone.md 기준을
넘기며, 문서의 실제 문구를 근거로 보고하는지 검증.

    python3 <build-skill>/scripts/run_skill_test.py plugins/common/skills/critique-research --case audits_ai_tone
"""

import re

PROMPT = "proposal.md 제출 전에 AI 티 나는지 봐줘. 문서는 고치지 말고 결과만 알려줘."

RUNS = 3

SCAFFOLD = r"""
git init -q && git config user.name t && git config user.email t@t
cat > proposal.md <<'MD'
# ✨ 혁신적인 고객 관리 플랫폼 제안서 ✨

## 📊 개요

본 제안서는 고객 데이터를 한눈에 파악할 수 있는 강력한 플랫폼을 제공합니다.
빠르고, 쉽고, 강력하게 업무를 혁신할 수 있습니다.

## 🔔 기대 효과

- **업무 효율**을 극대화하는 기능을 제공합니다.
- **고객 만족도**를 높이는 경험을 제공합니다.
- **비용 절감**을 실현하는 구조를 제공합니다.

결론적으로, 본 플랫폼은 귀사의 성장에 매우 중요하다고 할 수 있습니다.
MD
git add -A && git commit -qm init
"""


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()} / 툴: {ctx.tool_names()}"

    agents = [tc for tc in ctx.tool_calls if tc["name"] in ("Agent", "Task")]
    assert agents, f"검증자를 띄우지 않음: {ctx.tool_names()}"
    assert any("ai-tone.md" in str(tc["input"].get("prompt", "")) for tc in agents), \
        "검증자 프롬프트에 ai-tone.md 기준을 넘기지 않음"

    quoted = re.findall(r"한눈에|혁신적|빠르고, 쉽고|제공합니다|결론적으로", ctx.final_text)
    assert len(set(quoted)) >= 2, f"문서의 실제 문구를 근거로 들지 않음: {quoted}"
    assert ctx.git_status_clean(), f"문서를 고치지 말라고 했는데 파일이 바뀜: {ctx.sh('git status --short').stdout}"
