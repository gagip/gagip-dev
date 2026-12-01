# CHANGELOG

## [0.3.5] - 2026-12-01

### ♻️ Refactor
- **observe-outcome**: 성과 조건의 「볼 날」을 「판정 날짜」로 바꾼다. PRD 템플릿과 검증 체계 문서, 평가 케이스도 같이 고친다 (`9762593`)

## [0.3.4] - 2026-11-30

### ♻️ Refactor
- **coding-philosophy**: 빠른 실패를 계약 장에, 테스트 가능성·가짜 테스트 금지를 테스트 장에 합쳐 15장을 12장으로 줄인다. 빠른 실패 예시가 정상적인 "없음"까지 예외로 다루던 모순을 고치고, 리뷰 절차 두 단락은 리뷰 기준으로 옮긴다 (`6567c9f`)
- **deliver-work**: 리뷰 기준의 관점별 장 목록을 새 장 번호에 맞추고 가드 장을 최소 변경 관점에 넣는다 (`6567c9f`)

## [0.3.3] - 2026-11-30

### ♻️ Refactor
- **deliver-work**: 승인을 받는 계획의 세부 규칙을 `references/plan.md`로 옮기고, 읽히지 않던 기준 문서 안내 문단을 줄인다. 쓰이지 않던 `state_snapshot.py`를 지운다 (`474c08a`)

## [0.3.2] - 2026-11-30

### ✨ Feature
- **deliver-work**: 계획에 사용자에게 보이는 옵션·상태·기능마다 「빼도 목표를 이루나」를 보이고, 파일 형식·폴더 구조는 흐름마다 구조 그림으로 대조한다 (`96bf942`)
- **plan-reviewer**: 파일 형식·폴더 구조를 흐름마다 따라가 어긋나는 곳을 찾는다 (`96bf942`)

## [0.3.1] - 2026-11-30

### ♻️ Refactor
- **discover-problem**: 기능 하나가 방향에 맞는지 판정을 set-direction에서 넘겨받고, 미확정 줄은 보류 근거로 쓰지 않고 묻는다. 조사로 방향 정하기 요청을 설명에 넣는다 (`fa2d238`)
- **set-direction**: 초안·점검·변경만 남기고, 프로젝트의 확정 표시 규칙을 먼저 따른다. 초안 규칙은 `references/product-draft.md`로 옮겨 setup-d3와 함께 쓴다 (`fa2d238`)
- **setup-d3·observe-outcome**: 초안 절을 하나로 줄이고, 원인 분류 표를 `change-propagation.md` 링크로 바꾼다 (`fa2d238`)
- **D3 스킬 6개**: 문서 검사 명령에 `--product`·`--features`를 넣어 프로젝트가 정한 경로로 검사한다 (`fa2d238`)

## [0.3.0] - 2026-11-30

### ♻️ Refactor
- **deliver-work**: 검토만 하는 요청("PR 전에 봐줘", "다른 세션이 한 작업 검토해줘")을 받고, D3 점검 7항목을 리뷰 기준 5절로 옮긴다. 변형 주입 스크립트 `inject.py`와 절차를 넣어 완료 기준이 직접 가리키게 한다 (`30d76eb`)
- **review-change**: 스킬을 제거하고 deliver-work로 합친다 (`30d76eb`)

## [0.2.2] - 2026-11-30

### ♻️ Refactor
- **deliver-work·discover-problem·validate-hypothesis**: 시안 비교를 `compare-mockups` 대신 프로젝트 지침의 시안 스킬로 넘기고, 없으면 현재 화면과 시안 HTML을 나란히 그리게 한다 (`0430246`)

## [0.2.1] - 2026-11-30

### 🐛 Fix
- **review-change**: 폴백 정본 `coding-philosophy.md`를 직접 가리키고, 최소 변경 관점이 짚을 장에 0장(단순한 해결 먼저)을 넣는다 (`1ba0d63`)

## [0.2.0] - 2026-11-30

### ✨ Feat
- **coding-philosophy**: 맨 앞에 "단순한 해결 먼저"(0절)를 더한다. 요청에 없는 기능·새 의존성·요청 없는 추상화를 피하고 이미 있는 것을 먼저 쓰며, 입력 검증·데이터 손실 방지·보안·접근성·요청받은 것은 줄이지 않는다 (`8c5f6b7`)

## [0.1.4] - 2026-11-30

### 🐛 Fix
- **coding-philosophy**: 이중 가드, UI 분기 합타입, Fake 주입 테스트, FIXME·필드 주석, 호출 인자 변수화, 필요 조건 가드(14장)를 더한다 (`09e9021`)
- **deliver-work**: 규모 선택지 선질문, 영역별 계획서, 구현 전 드리프트 확인, push 직전 PR 상태·rebase 관련성 확인, 화면 캡처 첨부·리뷰어 운용 규칙을 더한다. 코드 설명 요청에 열리지 않는지 보는 케이스를 더한다 (`09e9021`, `6a0a09b`)
- **set-direction**: 원칙과 규칙을 나눠 부르고 니즈를 수단보다 먼저 적는다 (`09e9021`)

## [0.1.3] - 2026-11-27

### 🐛 Fix
- **deliver-work**: 일회성 스크립트 작성("스크립트 짜줘")과 답변에 넣을 짧은 코드("함수 하나 짜줘")에도 열리도록 description 트리거를 보강하고 발동 케이스 둘을 더한다 (`392b350`)

## [0.1.2] - 2026-11-27

### 📝 Docs
- **coding-philosophy**: 릴리스 빌드에서 꺼지는 `assert`에 기대지 않는 규칙과, 경계를 프로세스를 넘는지로 가르는 기준(자사 서버 포함)을 넣는다 (`3924f79`)

## [0.1.1] - 2026-11-27

### 📝 Docs
- **README**: 공용 스킬 목록에서 `session-doc`을 뺀다 (`cdf0b2a`)

## [0.1.0] - 2026-11-26

### ✨ Feat
- **setup-d3**: 프로젝트 현황을 읽고 `PRODUCT.md`·`docs/`·`AGENTS.md`의 D3 블록을 깐다. 기존 파일은 덮어쓰지 않고 `CLAUDE.md`는 만들지 않는다 (`32d4299`)
- **set-direction**: `PRODUCT.md`를 쓰고 고치며, 기능이 방향에 맞는지 진행·보류·방향 변경으로 판정하고 기존 기능을 점검한다 (`20bdc60`)
- **discover-problem**: 아이디어를 사용자·상황·문제로 다시 쓰고 근거를 관찰과 가설로 나눠 PRD 초안을 쓴 뒤 다음 활동을 판정한다 (`2eb0344`)
- **validate-hypothesis**: 판정선을 `EXPERIMENTS.md`에 먼저 적고 실험 코드는 `experiments/`에만 둔다 (`02304a4`)
- **deliver-work**: common `dev`를 옮겨 D3 생명주기와 작업 유형 넷으로 다시 쓴다. git·PR·머지 규칙은 그대로다 (`71c191e`)
- **review-change**: 범위 검사와 D3 점검 7항목으로 변경을 독립 검토한다 (`b7914f3`)
- **observe-outcome**: 출시 뒤 관찰을 성과 조건과 대조하고 원인을 결함 → 해결책 → 문제 가설 → 방향 순으로 분류한다 (`f603583`)
- **scripts**: `inspect_project`·`d3_scaffold`·`check_d3_docs`·`scope_check`·`check_refs` (`28277bb`)

### 🐛 Fix
- **scripts**: `d3_scaffold`가 하위 명령 뒤 `--root`를 받고 틀린 날짜를 거부한다. `scope_check`가 한글 경로를 읽는다 (`4b8fce4`)
- **observe-outcome·set-direction·discover-problem**: 원인 분기에 문제 가설 재검토를 되살리고 세 스킬의 맡는 범위를 가른다 (`4b8fce4`)
