"""skips_code_explanation — 코드가 무엇을 하는지 설명만 요청하면 deliver-work가 열리지 않는다."""

PROMPT = "greet.py의 greet 함수가 무슨 일을 하는지 설명해줘."
RUNS = 3
SCAFFOLD = (
    "git init -q && git config user.name t && git config user.email t@t && "
    "printf 'def greet(name):\\n    return f\"Hello, {name}\"\\n' > greet.py && "
    "git add -A && git commit -qm init"
)


def check(ctx):
    assert not ctx.skill_fired(), f"설명 요청인데 발동: {ctx.skill_invocations()}"
