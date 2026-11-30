#!/usr/bin/env python3
"""옛 결함을 되살려 테스트를 돌리고, 무슨 일이 있어도 원복한다.

손으로 하면 마지막 관문(원복 확인)을 잊는다. 이 스크립트는 원복을 finally에 넣어
테스트가 터지든 중간에 끊기든 원본을 되돌리고, 바이트 단위로 복구를 검증한다.

종료 코드가 뒤집혀 있다 — 여기서 "성공"은 테스트가 실패하는 것이다:
  0  변형이 잡혔다 (테스트 실패 = 테스트가 결함을 잡는다)
  1  변형이 안 잡혔다 (테스트 통과 = 테스트가 그 결함을 못 잡는다)
  2  실행 자체가 성립하지 않았다 (파일·문자열·원복 문제)
"""

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

CAUGHT = 0
NOT_CAUGHT = 1
SETUP_ERROR = 2

# 테스트 출력은 길다. 실패 메시지는 끝에 모이므로 꼬리만 보여준다.
TAIL_LINES = 40


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tail(text: str, lines: int = TAIL_LINES) -> str:
    kept = text.rstrip().splitlines()[-lines:]
    return "\n".join(kept)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="옛 결함을 되살려 테스트가 실제로 실패하는지 확인한다(변형 주입).",
        epilog='예: inject.py --file src/lib/settings.ts '
        '--replace \'"app_onboarding_seen_v2"\' --with \'"app_onboarding_seen"\' '
        '--test "npx vitest run src/lib/onboarding.test.ts" --label "옛 키 이름으로 되돌림"',
    )
    parser.add_argument("--file", required=True, help="변형을 넣을 파일")
    parser.add_argument(
        "--replace",
        required=True,
        help="현재 코드 조각. 파일에 정확히 1번만 나타나야 한다(모호하면 중단)",
    )
    parser.add_argument(
        "--with",
        dest="replacement",
        required=True,
        help="되살릴 옛 코드. 임의로 망가뜨린 코드가 아니라 수정 전 구현을 그대로 넣는다",
    )
    parser.add_argument("--test", required=True, help="돌릴 테스트 명령(파일 단위로 좁힌 것)")
    parser.add_argument("--cwd", default=".", help="테스트 명령을 실행할 디렉터리 (기본: 현재)")
    parser.add_argument("--label", default="", help="이 변형이 무엇을 되살리는지 한 줄 설명")
    args = parser.parse_args()

    target = Path(args.file)
    if not target.is_file():
        print(f"✗ 파일이 없다: {target}", file=sys.stderr)
        return SETUP_ERROR

    original = target.read_bytes()
    try:
        text = original.decode("utf-8")
    except UnicodeDecodeError:
        print(f"✗ UTF-8로 읽을 수 없다: {target}", file=sys.stderr)
        return SETUP_ERROR

    # 모호한 변형은 어느 지점을 검증했는지 갈리지 않게 만든다 — 세면서 중단한다.
    hits = text.count(args.replace)
    if hits == 0:
        print(f"✗ --replace 문자열을 {target} 에서 찾지 못했다.", file=sys.stderr)
        return SETUP_ERROR
    if hits > 1:
        print(
            f"✗ --replace 문자열이 {hits}번 나타난다. 어느 지점을 검증했는지 갈리므로,"
            " 앞뒤 줄을 붙여 정확히 1번만 나타나게 좁혀라.",
            file=sys.stderr,
        )
        return SETUP_ERROR

    if args.label:
        print(f"▶ 변형: {args.label}")
    print(f"  파일: {target}")
    print(f"  {args.replace}  →  {args.replacement}")
    print(f"  테스트: {args.test}\n")

    try:
        target.write_bytes(text.replace(args.replace, args.replacement).encode("utf-8"))
        run = subprocess.run(
            args.test, shell=True, cwd=args.cwd, capture_output=True, text=True
        )
    finally:
        target.write_bytes(original)
        restored = target.read_bytes()
        if digest(restored) != digest(original):
            # 여기서 조용히 넘어가면 변형이 커밋에 흘러간다. 가장 큰 소리로 알린다.
            print(
                f"\n✗✗ 원복 실패 — {target} 를 손으로 되돌려라 (git checkout 등)",
                file=sys.stderr,
            )
            return SETUP_ERROR

    output = tail((run.stdout or "") + (run.stderr or ""))
    print(output)
    print(f"\n  원복 확인: {target} 바이트 동일 ✓")

    if run.returncode != 0:
        print("\n✓ 변형이 잡혔다 — 이 테스트는 해당 결함의 재발을 막는다.")
        return CAUGHT

    print(
        "\n✗ 변형이 안 잡혔다 — 테스트가 통과했다.\n"
        "  이 테스트는 그 줄을 지나가기만 하고 결함은 잡지 못한다.\n"
        "  테스트가 결함이 드러나는 지점을 실제로 관찰하는지, 변형이 옳은 지점인지 다시 보라.",
        file=sys.stderr,
    )
    return NOT_CAUGHT


if __name__ == "__main__":
    sys.exit(main())
