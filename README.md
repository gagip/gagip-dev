# gagip-dev

Claude Code와 Codex에서 함께 쓰는 개인 개발 워크플로 플러그인 마켓플레이스다. 하나의
`plugins/<plugin>/skills/` 트리를 두 하네스가 공유하며, 하네스 전용 도구가 없는 경우에는 같은
목적의 대화·파일·순차 실행 폴백을 사용한다.

## 플러그인

| 플러그인 | 설명 | 상세 |
|---|---|---|
| `common` | 요구사항 인터뷰·시안 비교·조사·스킬 제작·세션 문서·회고 등 범용 도구 | [plugins/common/README.md](plugins/common/README.md) |
| `product-d3` | Product D3(Direction·Discovery·Delivery) 순환: 방향 문서, 문제 탐색, 가설 실험, 구현·리뷰·PR, 성과 관찰. `common` 필요 | [plugins/product-d3/README.md](plugins/product-d3/README.md) |
| `game-design` | 게임 재미 요소를 작동하는 웹 체험판으로 빠르게 찾는 게임 기획 스킬 | [plugins/game-design/README.md](plugins/game-design/README.md) |

## 설치

### Claude Code

```text
/plugin marketplace add gagip/gagip-dev
/plugin install common@gagip-dev
/plugin install product-d3@gagip-dev
/plugin install game-design@gagip-dev
```

### Codex CLI

```bash
codex plugin marketplace add gagip/gagip-dev
codex plugin add common@gagip-dev
codex plugin add product-d3@gagip-dev
codex plugin add game-design@gagip-dev
```

Codex는 저장소의 marketplace를 현재 작업 디렉터리만으로 자동 등록하지 않으므로 최초 한 번
`marketplace add`가 필요하다. 업데이트 후에는 `codex plugin marketplace upgrade gagip-dev`로
원격 snapshot을 갱신한 뒤 필요한 플러그인을 다시 설치한다.

## 호환성

- 배포 스킬 14개 모두 Claude Code와 Codex에서 사용할 수 있다.
- `common:build-skill`의 워크플로는 두 하네스에서 쓰지만, 번들된 테스트 러너(`run_skill_test.py`)는
  `claude` CLI가 필요하다. 없는 하네스에서는 테스트 케이스를 수동 실행하고 사람이 확인한다.
- `allowed-tools`, `argument-hint`, `model` 같은 Claude Code frontmatter는 그대로 유지한다.
  Codex는 모르는 필드를 무시하고 `name`·`description`을 사용한다.

## 개발 및 검증

매니페스트·marketplace·플러그인 README의 중복 정보는 아래 검사로 맞춘다.

```bash
python3 scripts/check_consistency.py
```

Claude Code에서는 커밋 직전 훅이 이 검사를 자동 실행한다. 다른 하네스에서는 커밋 전에 수동으로
실행한다.

## 요구사항

- `gh` CLI: GitHub 이슈·PR 관련 스킬
- Python 3: 보고서 생성과 검증 스크립트
