"""Build an offline dashboard from local Codex counters."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import webbrowser
from contextlib import contextmanager


try:
    from compression.zstd import ZstdError
except ImportError:
    ZstdError = OSError


@contextmanager
def lines(path):
    if path.suffix != ".zst":
        with path.open("rb") as stream:
            yield stream
        return
    try:
        from compression import zstd
    except ImportError:
        with subprocess.Popen(["zstd", "-dc", str(path.resolve())],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
            with proc.stdout as stream:
                yield stream
            if proc.wait():
                raise OSError("zstd failed")
    else:
        with zstd.open(path, "rb") as stream:
            yield stream


def summarize(stream):
    best = None
    seen = {}
    previous = None
    consecutive = spaced = unknown = 0
    repeats = calls = peak = errors = 0
    for line in stream:
        try:
            record = json.loads(line)
            p = record["payload"]
            kind = p["type"]
            if kind in ("function_call", "custom_tool_call"):
                key = hashlib.sha256(json.dumps(
                    [p.get("name"), p.get("arguments", p.get("input"))],
                    sort_keys=True).encode()).digest()
                try:
                    now = dt.datetime.fromisoformat(record.get("timestamp", "").replace("Z", "+00:00"))
                    if now.tzinfo is None:
                        now = None
                except (ValueError, AttributeError, TypeError):
                    now = None
                if key in seen:
                    repeats += 1
                    last = seen[key]
                    if not now or not last or now < last:
                        unknown += 1
                    elif previous == key and (now - last).total_seconds() <= 60:
                        consecutive += 1
                    else:
                        spaced += 1
                previous = key
                seen[key] = now
                calls += 1
            elif kind in ("function_call_output", "custom_tool_call_output"):
                peak = max(peak, len(line))
            elif kind == "token_count" and p.get("info"):
                usage = p["info"].get("total_token_usage")
                if not usage:
                    continue
                x, y, z = (usage["input_tokens"], usage["output_tokens"],
                           usage.get("cached_input_tokens", 0))
                if any(type(v) is not int or v < 0 for v in (x,y,z)) or z > x:
                    raise ValueError
                if best is None or x + y >= sum(best):
                    best = [x-z, y, z]
        except (KeyError, TypeError, ValueError, AttributeError):
            errors += 1
    return (best + [calls, repeats, peak, consecutive, spaced, unknown] if best else None), errors


def scan(root, days=90, today=None):
    today = today or dt.date.today()
    report = dict(end=today.isoformat(), rows=[], skipped=0, malformed=0, empty=0)
    for path in sorted(root.glob("*/*/*/*.jsonl*")):
        if not path.name.endswith((".jsonl", ".jsonl.zst")) or path.is_symlink():
            continue
        try:
            date = dt.date(*map(int, path.relative_to(root).parts[:3]))
            if not 0 <= (today-date).days < days:
                continue
            with lines(path) as stream:
                row, invalid = summarize(stream)
            report["malformed"] += invalid
            if row:
                report["rows"].append([date.isoformat()] + row)
            else:
                report["empty"] += 1
        except (ValueError, OSError, EOFError, ZstdError):
            report["skipped"] += 1
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    home = Path(os.environ.get("CODEX_HOME", Path.home()/".codex"))
    parser.add_argument("--root", type=Path, default=home/"sessions")
    parser.add_argument("--no-open", action="store_true")
    parser.add_argument("--summary-json", action="store_true",
                        help="Print counts only and keep the previous report on empty scans")
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("No session folder. Set --root to your Codex sessions directory.")
    data = scan(args.root, days=366)
    summary = dict(sessions=len(data["rows"]), skipped=data["skipped"],
                   malformed=data["malformed"], empty=data["empty"])
    if args.summary_json and not data["rows"]:
        print(json.dumps(summary))
        return
    template = Path(__file__).with_name("index.html").read_text(encoding="utf8")
    output = Path.home()/".codex-lens"
    output.mkdir(mode=0o700, exist_ok=True)
    page = output/"report.html"
    if page.is_symlink():
        raise OSError("Refusing to overwrite a symlink")
    html = template.replace("const local=null;", "const local="+json.dumps(data)+";")
    with tempfile.NamedTemporaryFile(dir=output, delete=False, mode="w", encoding="utf8") as tmp:
        temp = Path(tmp.name)
        try:
            tmp.write(html)
            tmp.close()
            temp.replace(page)
        finally:
            temp.unlink(missing_ok=True)
    if args.summary_json:
        print(json.dumps(summary))
    else:
        print(page, "sessions:", summary["sessions"], "skipped:", data["skipped"],
              "malformed:", data["malformed"], "no counters:", data["empty"])
    if not args.no_open:
        webbrowser.open(page.as_uri())


if __name__ == "__main__":
    main()
