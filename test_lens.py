import datetime
import io
import json
from pathlib import Path
import tempfile
import unittest
from lens import scan, summarize


def event(kind, **kwargs):
    return (json.dumps(dict(payload=dict(type=kind, **kwargs)))+"\n").encode()


def counter(x=100, y=7, z=80):
    return event("token_count", info={"total_token_usage": dict(
        input_tokens=x, output_tokens=y, cached_input_tokens=z)})


class Tests(unittest.TestCase):
    def test_cumulative(self):
        row, errors = summarize(io.BytesIO(counter()*2+counter(90)))
        self.assertEqual(row[:3], [20,7,80])
        self.assertEqual(errors, 0)

    def test_invalid(self):
        row, errors = summarize(io.BytesIO(b'{\n'+counter(10)+counter()))
        self.assertEqual(errors, 2)
        self.assertEqual(row[0], 20)

    def test_repeats_and_privacy(self):
        call = event("function_call", name="fixture", arguments="PRIVATE")
        out = event("function_call_output", output="PRIVATE")
        row, _ = summarize(io.BytesIO(call*2+out+counter()))
        self.assertEqual(row[3:], [2,1,len(out),0,0,1])

    def test_spacing(self):
        def call(stamp, name="PRIVATE"):
            return (json.dumps(dict(timestamp="2026-12-"+stamp+"Z",
                payload=dict(type="function_call", name=name)))+"\n").encode()
        row, errors = summarize(io.BytesIO(
            call("01T00:00:00")+call("01T00:01:00")+call("01T00:01:01","other")+
            call("01T00:01:02")+call("02T00:01:02")+call("01T00:01:03")+counter()))
        self.assertEqual((errors,row[3:]), (0,[6,4,0,1,2,1]))
        self.assertNotIn("PRIVATE", str(row))

    def test_range(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root/"2026/01/01"
            folder.mkdir(parents=True)
            (folder/"sample.jsonl").write_bytes(counter())
            date = datetime.date(2026,1,2)
            self.assertEqual(len(scan(root,2,date)["rows"]),1)
            self.assertFalse(scan(root,1,date)["rows"])

    def test_demo(self):
        html = Path(__file__).with_name("index.html").read_text(encoding="utf8")
        self.assertEqual(html.count("const local=null;"),1)
        for value in ("fetch(", "XMLHttpRequest", "sendBeacon", "src=\"https://"):
            self.assertNotIn(value,html)

    def test_mac_summary(self):
        import subprocess, sys, os
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)/"本地 sessions"
            folder.mkdir()
            report = Path(tmp)/".codex-lens"/"report.html"
            report.parent.mkdir()
            report.write_text("previous")
            def run():
                result = subprocess.check_output([
                    sys.executable, str(Path(__file__).with_name("lens.py")),
                    "--root", str(folder), "--no-open", "--summary-json"],
                    env=dict(os.environ, HOME=tmp, USERPROFILE=tmp))
                self.assertNotIn(tmp.encode(), result)
                return json.loads(result)
            self.assertEqual(run()["sessions"], 0)
            self.assertEqual(report.read_text(), "previous")
            day = folder/datetime.date.today().strftime("%Y/%m/%d")
            day.mkdir(parents=True)
            (day/"demo.jsonl").write_bytes(counter())
            self.assertEqual(run()["sessions"], 1)
            self.assertIn("const local={", report.read_text(encoding="utf8"))
            if os.name == "posix":
                self.assertEqual(report.stat().st_mode & 0o777, 0o600)
