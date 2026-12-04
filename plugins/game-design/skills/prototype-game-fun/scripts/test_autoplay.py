"""autoplay.py 계약 테스트. Chrome이 없으면 건너뛴다. 실행: python3 -m unittest test_autoplay.py"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autoplay  # noqa: E402

TEMPLATE = HERE.parent / "assets" / "prototype.template.html"


def play(page: Path, test_js: str | None) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(HERE / "autoplay.py"), str(page)]
    with tempfile.TemporaryDirectory() as d:
        if test_js is not None:
            t = Path(d) / "t.js"
            t.write_text(test_js, encoding="utf-8")
            cmd += ["--test", str(t)]
        return subprocess.run(cmd, capture_output=True, text=True, timeout=180)


@unittest.skipUnless(autoplay.find_chrome(), "Chrome 없음")
class AutoplayTest(unittest.TestCase):
    def test_template_plays_to_end_and_shows_verdict(self):
        r = play(TEMPLATE, 'for(let d=0;d<14;d++){click("#act");G_tick();}log(G_state().done,q("#verdict").hidden)')
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('"true false"', r.stdout)

    def test_missing_target_fails(self):
        r = play(TEMPLATE, 'click("#nope")')
        self.assertEqual(r.returncode, 1)
        self.assertIn("없는 대상", r.stdout)

    def test_load_time_error_is_caught(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "broken.html"
            p.write_text("<!DOCTYPE html><html><head></head><body><script>undefinedFn()</script></body></html>", encoding="utf-8")
            r = play(p, None)
        self.assertEqual(r.returncode, 1)
        self.assertIn("undefinedFn", r.stdout)


if __name__ == "__main__":
    unittest.main()
