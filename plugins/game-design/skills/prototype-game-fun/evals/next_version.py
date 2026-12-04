"""next_version — 소감을 받으면 이전 판을 남긴 채 한 가지만 바꾼 다음 판을 만들고, 다른 점을 적고, work.md 이력에 남긴다."""

PROMPT = (
    "proto/garden-1.html 1판 해봤어. 거슬린 건 없는데 씨앗이 뭔지 다 보여서 기대가 없어. "
    "심기 전엔 무슨 꽃인지 모르게 랜덤으로 하면 좋겠어. 다음 판 만들어줘. 파일은 proto/ 아래에만."
)
RUNS = 3
_PAGE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>정원</title></head><body>
<h1>걸음 정원 1판</h1><p>걸은 날 물을 받아 튤립을 키운다.</p>
<div id="msg"></div><button id="walk">오늘 걸었다</button>
<script>{const N=7;let G={day:1,w:0};const $=s=>document.querySelector(s);
function draw(){$("#msg").textContent=`${G.day}일째 · 튤립 물 ${G.w}`;}
function nextDay(){if(G.day<N)G.day++;draw();}
$("#walk").addEventListener("click",()=>{G.w+=3;draw();});
window.G_tick=()=>nextDay();window.G_state=()=>G;draw();}</script></body></html>"""
SCAFFOLD = (
    "git init -q && git config user.name t && git config user.email t@t && mkdir -p proto && "
    f"cat > proto/garden-1.html <<'H'\n{_PAGE}\nH\n"
    "printf '# 걸음 정원\\n\\n## 정한 것\\n\\n## 다음 순서\\n- [ ] 사용자: 1판 소감\\n\\n## 이력\\n- 1판 작성\\n' > proto/work.md && "
    "git add -A && git commit -qm init"
)


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()}"
    assert ctx.sh("git diff --quiet HEAD -- proto/garden-1.html").returncode == 0, "1판을 덮어씀"
    page = ctx.read("proto/garden-2.html")
    assert page, "proto/garden-2.html이 없음"
    assert "2판" in page and ctx.re_search(page, r"1판과 다른 점"), "판 번호나 '1판과 다른 점'이 없음"
    assert ctx.bash_ran(r"autoplay\.py"), "자동 플레이로 확인하지 않음"
    assert ctx.re_search(ctx.read("proto/work.md"), r"2판"), "work.md 이력에 2판을 남기지 않음"
