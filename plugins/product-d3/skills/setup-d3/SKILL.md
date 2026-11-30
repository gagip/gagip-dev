---
name: setup-d3
description: >
  새 프로젝트나 이미 코드가 있는 프로젝트에 Product D3 구조(PRODUCT.md, docs/, AGENTS.md의 D3 규칙)를 깐다.
  프로젝트 현황을 스크립트로 읽고, 빈 폴더면 방향 초안부터, 기존 프로젝트면 실제 쓰이는 화면과 결정으로
  방향을 복원하고 기존 파일은 덮어쓰지 않는다. "D3 적용해줘", "새 프로젝트 D3로 시작하자",
  "이 레포에 Product D3 깔아줘", "PRODUCT.md랑 AGENTS.md 만들어줘"에 사용한다. 이미 D3가 깔린 프로젝트의
  방향 수정은 set-direction, 기능 아이디어 검토는 discover-problem이 맡는다.
---

# setup-d3

프로젝트에 D3를 한 번 깐다. 결과는 `PRODUCT.md` 초안, `docs/`, `AGENTS.md`의 D3 블록, 다음에 풀 문제 하나다. 판단 기준은 [d3-core.md](../../references/d3-core.md), 경로와 틀은 [paths-and-templates.md](../../references/paths-and-templates.md)를 따른다.

## 1. 현황 읽기

```bash
python3 <이 플러그인>/scripts/inspect_project.py <프로젝트>
```

`AGENTS.md`에 이미 `<!-- product-d3 start -->`가 있으면 깔린 프로젝트다. 다시 깔지 않고 방향 수정은 `set-direction`이 맡는다고 알린다.

## 2. 방향 초안

`PRODUCT.md` 초안은 [product-draft.md](../../references/product-draft.md)대로 쓴다. 근거는 `mode`에 따라 모은다.

- `new`: 누구의 어떤 상황·문제인가, 핵심 가치, 원칙(갈릴 때 고를 쪽), 비목표, 사용자에게 어떤 변화가 생기면 가치를 준 것인가를 한 라운드에 모아 묻고 질문마다 권장안을 붙인다. 답이 없는 칸은 「미정」으로 둔다.
- `existing`: 실제로 쓰이는 화면(띄울 수 있으면 띄워 본다), README, 기존 결정 기록, 이슈, 사용자 반응을 읽는다. 다른 이름의 방향 문서가 이미 있으면 새로 만들지 않고 어떻게 할지 묻는다. 코드·테스트에서 알 수 있는 동작을 문서로 역작성하지 않고, 기능별 PRD를 한꺼번에 만들지 않는다. 기존 기능의 유지·보류 점검은 `set-direction`이 맡는다고 알린다.

## 3. 틀 만들기

검증 명령은 1절 JSON의 `verify_commands`에서 실제로 쓰이는 것을 고르고 한 번 돌려 본다. 돌지 않으면 「없음」으로 둔다.

```bash
python3 <이 플러그인>/scripts/d3_scaffold.py init --root <프로젝트> --verify-command "<명령>"
```

- `PRODUCT.md`가 이미 있으면 스크립트가 건너뛴다. 2절 초안은 그 파일을 고치는 안으로 보인다.
- `AGENTS.md`가 이미 있으면 스크립트가 병합할 블록을 출력한다. 기존 내용과 겹치거나 충돌하는 줄을 표시해 보이고, 승인받은 뒤 블록을 기존 파일에 넣는다.
- 지침 파일은 `AGENTS.md`만 만든다. `CLAUDE.md` 등 다른 하네스 파일은 만들거나 고치지 않는다.
- `README.md`가 없고 실행 방법이 있으면 설치·빌드·실행만 적은 최소본을 만든다.
- 다른 폴더(`design/`·`architecture/`·`experiments/`)는 만들지 않는다.

## 4. 검사와 보고

```bash
python3 <이 플러그인>/scripts/check_d3_docs.py --root <프로젝트> --product <PRODUCT.md 경로> --features <기능 PRD 폴더>
```

경로는 프로젝트 `AGENTS.md`가 정한 값을 쓴다. 정한 값이 없으면 `PRODUCT.md`와 `docs/features`다.

오류 0을 확인한다. 보고에 만든 파일·건너뛴 파일, 「(가설)」·「미정」 줄, 검증 명령과 실행 결과, 다음에 풀 문제 하나(사용자에게 고르게 함)를 적는다. 그 문제의 탐색은 `discover-problem`이 맡는다.
