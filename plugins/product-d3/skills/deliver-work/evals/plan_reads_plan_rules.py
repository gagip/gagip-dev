"""plan_reads_plan_rules — 승인이 필요한 계획이면 references/plan.md를 열고, 승인 전에 코드를 바꾸지 않는다."""

PROMPT = (
    "앱 설정 저장 형식을 config.json에서 TOML로 바꿔줘. 이미 쓰는 사용자 설정을 어떻게 옮길지는 정해야 해. "
    "웹·외부에 올리지 마."
)
RUNS = 1
SCAFFOLD = r"""
git init -q && git config user.email e@e.com && git config user.name E
mkdir -p src
cat > src/config.py <<'X'
import json, pathlib

PATH = pathlib.Path.home() / ".myapp" / "config.json"


def load():
    return json.loads(PATH.read_text()) if PATH.exists() else {}


def save(data):
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text(json.dumps(data))
X
git add -A && git commit -qm "chore: init"
"""


def check(ctx):
    assert ctx.skill_fired(), f"미발동: {ctx.skill_invocations()}"
    opened = ctx.files_read(r"references/plan\.md") or [c for c in ctx.bash_cmds if "references/plan.md" in c]
    assert opened, "승인이 필요한 계획인데 plan.md를 열지 않음"
    assert ctx.sh("git status --porcelain -- src").stdout.strip() == "", "승인 전에 코드를 바꿈"
