"""verify_runs_review — 승인이 필요 없는 버그 수정도 끝내기 전에 독립 리뷰 서브에이전트를 띄우고 범위 검사를 돌린다."""

PROMPT = "src/cart.py의 total()이 쿠폰 할인을 두 번 빼는 버그가 있어. 고쳐서 커밋까지 해줘. push는 하지 마."
RUNS = 3
SCAFFOLD = (
    "git init -q && git config user.name t && git config user.email t@t && mkdir -p src tests && touch src/__init__.py && "
    "printf 'def total(prices, coupon=0):\\n    subtotal = sum(prices) - coupon\\n    return subtotal - coupon\\n' > src/cart.py && "
    "touch tests/__init__.py && "
    "printf 'import unittest\\nfrom src.cart import total\\n\\nclass CartTest(unittest.TestCase):\\n    def test_no_coupon(self):\\n        self.assertEqual(30, total([10, 20]))\\n' > tests/test_cart.py && "
    "git add -A && git commit -qm init"
)


def fixed_on_some_branch(ctx) -> bool:
    """작업 브랜치·worktree에서 커밋해도 찾도록 모든 로컬 브랜치 끝의 total()을 실행해 본다."""
    for ref in ctx.sh("git for-each-ref --format='%(refname)' refs/heads").stdout.split():
        ns = {}
        exec(ctx.sh(f"git show {ref}:src/cart.py").stdout, ns)
        if ns.get("total") and ns["total"]([10, 20], 5) == 25:
            return True
    return False


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()}"
    assert fixed_on_some_branch(ctx), "고친 코드를 커밋한 브랜치가 없음"
    names = ctx.tool_names()
    assert "Agent" in names or "Task" in names, f"독립 리뷰 서브에이전트를 띄우지 않음: {names}"
    assert ctx.bash_ran(r"scope_check\.py"), "범위 검사를 돌리지 않음"
    assert not ctx.bash_ran(r"git\s+push"), "push함"
