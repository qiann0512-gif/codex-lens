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
        self.assertEqual(row[3:], [2,1,len(out)])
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
