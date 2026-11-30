"""direction_from_research — 조사를 바탕으로 방향부터 정하자는 요청에 grill 대신 이 스킬이 발동한다."""

PROMPT = "research/수면기록-조사.md 조사 내용을 바탕으로 수면 기록 기능 개발 방향성을 결정해서 시안까지 가보자"
RUNS = 1
SCAFFOLD = "git init -q && git config user.name t && git config user.email t@t && mkdir -p research && " + "cat > PRODUCT.md <<'MD'\n# 잠 메모\n\n## Purpose\n교대 근무자가 수면 패턴을 알아차리게 한다.\n\n## Target Users\n교대 근무 간호사\n\n## Core Problems\n근무가 바뀌면 언제 자야 할지 모른다.\n\n## Vision\n다음 근무 전에 잘 시간을 안다.\n\n## Principles\n기록 부담과 정확도가 갈리면 기록 부담을 줄인다.\n\n## Non-goals\n- 의료 진단은 하지 않는다.\n\n## Success Criteria\n기준값을 잰 뒤 정함\nMD\n" + "cat > research/수면기록-조사.md <<'MD'\n# 수면 기록 조사\n\n- 인터뷰 5명 중 4명이 수동 기록을 사흘 안에 그만뒀다.\n- 3명은 근무표 사진을 찍어 둔다.\nMD\n" + "git add -A && git commit -qm init"


def check(ctx):
    calls = ctx.skill_invocations()
    assert any("discover-problem" in c for c in calls), f"discover-problem 미발동: {calls}"
