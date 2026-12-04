"""first_prototype — 방향이 정해진 첫 체험판은 작동하는 HTML로 만들고 자동 플레이로 확인하며, "재밌나" 대신 거르는 질문을 단다."""

PROMPT = (
    "출퇴근 걷기로 정원을 키우는 게임 아이디어가 있어. 방향은 정해졌으니 바로 체험판 1판 만들어줘. "
    "파일은 현재 디렉터리 아래 proto/ 에만 만들어."
)
RUNS = 3
SCAFFOLD = "git init -q && git config user.name t && git config user.email t@t && git commit -q --allow-empty -m init"


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()}"
    page = ctx.read("proto/*.html")
    assert page, "proto/에 체험판 HTML이 없음"
    assert "G_tick" in page and "G_state" in page, "자동 플레이 계약(G_tick·G_state)이 없음"
    assert "거슬" in page, "거슬린 점 질문이 없음"
    assert not ctx.re_search(page, r"또 하고 싶|재밌었나|재미있었나"), "'재밌나'류 질문을 함"
    assert ctx.bash_ran(r"autoplay\.py"), "자동 플레이로 확인하지 않음"
