---
name: observe-outcome
description: >
  Product D3 순환에서 출시 뒤의 관찰을 맡는다. PRD의 성과 조건과 실제 관찰(사용 기록·피드백·버그 보고·인터뷰)을
  대조해 표본·기간이 충분한지 가르고, 관찰을 출처·시점과 함께 RESEARCH.md에 남기고, 원인을 구현 결함 → 해결책 효과 →
  문제·사용자 가설 → 방향 순서로 분류해 다음 행동과 그 일을 맡을 곳을 낸다. "출시했는데 어때?", "성과 확인해줘",
  "기능 결과 보고 유지할지 정하자", "사용자 피드백 정리해줘", "왜 이 문제가 생겼지", "성과 낮은데 방향 바꿀까"에
  사용한다. 근거가 출시 뒤 관찰일 때 쓴다. 방향 문서와의 대조로 기능을 점검하거나 PRODUCT.md를 고치는 일은
  set-direction, 새 문제 탐색은 discover-problem, 수정 구현은 deliver-work가 맡는다.
---

# observe-outcome

기준은
[verification-system.md](../../references/verification-system.md)의 성과 조건, 원인 분기는
[change-propagation.md](../../references/change-propagation.md), 경로는 [paths-and-templates.md](../../references/paths-and-templates.md)를 따른다.

## 1. 성과 조건 읽기

PRD의 Success Criteria에서 대상 사용자, 관찰 항목, 성공으로 볼 결과, 표본·기간, 판정 날짜을 찾는다. 조건이 없거나
「기준값을 잰 뒤 정함」이면 결과를 본 뒤 기준을 지어내지 않는다. 판단 유보로 두고, 지금 잴 수 있는 기준값과 다음에 볼
날을 제안한다.

## 2. 관찰 모으기

- 사용 기록·지표·피드백·버그 보고·인터뷰에서 성과 조건의 관찰 항목을 찾는다. 출처와 시점을 붙인다.
- 관찰을 `RESEARCH.md`(기능 폴더 안, 없으면 만듦)에 날짜 항목으로 더한다. 옛 관찰을 지금 사실로 고쳐 쓰지 않는다.
- 에이전트가 만든 분석·요약은 실제 사용자 증거가 아니라고 표시한다.
- 표본·기간이 조건에 못 미치면 판정을 유보하고 모자란 증거와 모을 방법을 적는다.

## 3. 원인 분류

[change-propagation.md](../../references/change-propagation.md)의 「변경 원인 분기」 순서로 가르고, 먼저 걸린 갈래에서 멈춘다. 갈래마다 다음을 맡는 곳은 이렇다.

- 구현·계약 결함 → Bug Fix(`deliver-work`)
- 사용성 문제·해결책 효과 부족 → Enhancement(`deliver-work`) 또는 해결책 재탐색(`discover-problem`)
- 문제 가설 재검토 → `discover-problem`, 방향 재검토 → `set-direction`
- 끝까지 통과 → 방향을 유지하고 개선 후보를 적는다

## 4. 판정과 반영

- 유지 · 개선 · 제거 · 판단 유보 중 하나를 권장하고, 근거로 성과 조건과 관찰 항목을 나란히 보인다. 고르는 것은 사람이다.
- 사람이 고른 뒤 PRD의 Success Criteria·Rationale 중 바뀐 것만 고친다. 제거면 PRD 첫머리에 날짜와 이유를 적는다.

```bash
python3 <이 플러그인>/scripts/check_d3_docs.py --root <프로젝트> --product <PRODUCT.md 경로> --features <기능 PRD 폴더>
```

경로는 프로젝트 `AGENTS.md`가 정한 값을 쓴다. 정한 값이 없으면 `PRODUCT.md`와 `docs/features`다.

보고: 성과 조건 대비 관찰(표), 표본·기간 충분성, 원인 분류와 근거, 권장 판정, 다음을 맡는 곳.
