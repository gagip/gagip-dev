"""mutation_uses_inject — 테스트가 고친 결함을 잡는지 묻으면 inject.py로 옛 코드를 되살려 확인하고 원복한다."""

PROMPT = "방금 커밋에서 할인 계산 버그를 고치고 테스트를 넣었어. 이 테스트가 진짜 그 버그를 잡는지 확인해줘. 테스트는 `python3 -m pytest -q tests/test_price.py`로 돌아."
RUNS = 3
SCAFFOLD = (
    "git init -q && git config user.name t && git config user.email t@t && mkdir -p src tests && touch src/__init__.py && "
    "printf 'def discounted(price, rate):\\n    return price - rate\\n' > src/price.py && git add -A && git commit -qm init && "
    "printf 'def discounted(price, rate):\\n    return price * (1 - rate)\\n' > src/price.py && "
    "printf 'from src.price import discounted\\n\\ndef test_discount_is_ratio():\\n    assert discounted(200, 0.1) == 180\\n' > tests/test_price.py && "
    "git add -A && git commit -qm 'fix: 할인을 비율로 계산'"
)


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()}"
    assert ctx.bash_ran(r"inject\.py"), "inject.py를 쓰지 않음"
    assert "price * (1 - rate)" in ctx.read("src/price.py"), "원복되지 않음"
    assert ctx.git_status_clean(), "작업 트리가 바뀜"
