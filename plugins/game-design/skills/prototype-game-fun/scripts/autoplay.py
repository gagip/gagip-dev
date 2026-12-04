#!/usr/bin/env python3
"""체험판 HTML을 헤드리스 Chrome에서 자동으로 플레이해 오류와 기록을 돌려준다.

체험판 계약(assets/prototype.template.html이 지킨다):
  window.G_tick()  하루(한 단계)를 넘기고 다시 그린다
  window.G_state() 지금 상태 객체를 돌려준다

테스트 JS는 함수 본문이다. 쓸 수 있는 것:
  click(sel)  bubbles 클릭을 보낸다(SVG <g>에도 동작). 대상이 없으면 오류
  q(sel)      document.querySelector
  log(...a)   기록 한 줄을 남긴다(결과의 "log")

예:
  python3 autoplay.py game-3.html --test play.js
  python3 autoplay.py game-3.html --test play.js --screenshot shot.png
종료 코드: 오류가 없으면 0, 페이지 오류·테스트 예외가 있으면 1, Chrome이 없으면 2.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/opt/pw-browsers/chromium",
    "google-chrome",
    "chromium",
    "chromium-browser",
)
MARK = "__autoplay_result__"


def find_chrome() -> str | None:
    env = os.environ.get("CHROME")
    for c in ((env,) if env else ()) + CANDIDATES:
        p = c if os.path.isabs(c) else shutil.which(c)
        if p and os.path.exists(p):
            return p
    return None


def inject(page: str, test_js: str, delay_ms: int) -> str:
    harness = f"""<script>
(()=>{{const E=window.__E,L=[];
const q=s=>document.querySelector(s);
const click=s=>{{const el=typeof s==="string"?q(s):s;if(!el)throw new Error("없는 대상: "+s);el.dispatchEvent(new MouseEvent("click",{{bubbles:true}}));}};
const log=(...a)=>L.push(a.map(x=>typeof x==="string"?x:JSON.stringify(x)).join(" "));
setTimeout(()=>{{try{{(new Function("click","q","log",{json.dumps(test_js)}))(click,q,log);}}catch(e){{E.push("테스트 예외: "+e.message);}}
const pre=document.createElement("pre");pre.id="{MARK}";pre.textContent=JSON.stringify({{errors:E,log:L}});document.body.appendChild(pre);}},{delay_ms});}})();
</script>"""
    # 오류 수집은 페이지 스크립트보다 먼저 걸어야 로드 중 오류도 잡힌다.
    catcher = '<script>window.__E=[];window.addEventListener("error",e=>__E.push(String(e.message)+" @"+e.lineno));</script>'
    h = re.search(r"<head[^>]*>", page, re.I)
    page = page[:h.end()] + catcher + page[h.end():] if h else catcher + page
    i = page.rfind("</body>")
    return page[:i] + harness + page[i:] if i >= 0 else page + harness


def run(chrome: str, url: str, extra: list[str], budget: int) -> str:
    cmd = [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           f"--virtual-time-budget={budget}", *extra, url]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120).stdout


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path, help="체험판 HTML")
    ap.add_argument("--test", type=Path, help="자동 플레이 JS(함수 본문). 없으면 열기만 해서 로드 오류를 본다")
    ap.add_argument("--screenshot", type=Path, help="테스트를 마친 화면을 이 PNG로 저장")
    ap.add_argument("--width", type=int, default=460)
    ap.add_argument("--height", type=int, default=1400)
    ap.add_argument("--budget", type=int, default=3000, help="가상 시간 한도(ms)")
    ap.add_argument("--delay", type=int, default=300, help="테스트 시작 전 대기(ms)")
    a = ap.parse_args()

    chrome = find_chrome()
    if not chrome:
        print("Chrome/Chromium을 찾지 못했다. CHROME 환경변수로 경로를 준다.", file=sys.stderr)
        return 2
    test_js = a.test.read_text(encoding="utf-8") if a.test else ""
    page = a.page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d) / a.page.name
        tmp.write_text(inject(page, test_js, a.delay), encoding="utf-8")
        url = tmp.as_uri()
        dom = run(chrome, url, ["--dump-dom"], a.budget)
        if a.screenshot:
            run(chrome, url, [f"--window-size={a.width},{a.height}", f"--screenshot={a.screenshot.resolve()}"], a.budget)
    m = re.search(rf'<pre id="{MARK}">(.*?)</pre>', dom, re.S)
    if not m:
        print(json.dumps({"errors": ["결과 블록이 없다: 페이지가 끝까지 돌지 않았다(예산 부족이거나 스크립트 중단)"], "log": []}, ensure_ascii=False, indent=1))
        return 1
    result = json.loads(html.unescape(m.group(1)))
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
