# Codex Lens

**1.3.0** · Within a session, identical tool calls are consecutive if adjacent and at most 60 seconds apart. Other timed repeats are spaced. Missing or reversed timestamps and older CSV totals stay unclassified. Counts alone cannot establish failures or waste.

**Which Codex session used the most tokens?** Explore usage spikes, cache hits and repeated tool calls on your own computer. Free, open source and available in English and Chinese.

[**30-second challenge**](https://qiann0512-gif.github.io/codex-lens/tour.html) · [**Try the interactive demo**](https://qiann0512-gif.github.io/codex-lens/) · [Download source](https://github.com/qiann0512-gif/codex-lens/archive/refs/heads/main.zip) · [简体中文](README.zh-CN.md) · [Changelog](CHANGELOG.md)

[![30 days of simulated Codex usage across 65 sessions. Peak day December 14.](usage-preview.svg)](https://qiann0512-gif.github.io/codex-lens/)

## Local workflow review and yearly recap

Run the scanner again for up to 366 days of history. **Save report** writes a text review of the filtered sessions. **Recap PNG** uses the year of the latest snapshot and includes all available sessions in that year, independent of chart filters. Missing files and partial CSVs can reduce totals. The card contains aggregate usage and dates. Check it before sharing.

[Desktop downloads](https://github.com/qiann0512-gif/codex-lens/releases) · Match the ZIP to your architecture and check SHA256SUMS.txt. Windows x64 users can unpack and run CodexLens.exe.

### Mac app · 1.3.1

On Apple silicon with macOS 13 or later, extract CodexLens-macOS-arm64.zip and open Codex Lens.app. Choose **Scan & open**. For a custom location, choose the sessions directory containing year folders. Finder launches may not inherit your shell’s CODEX_HOME. Empty scans keep your previous report. A successful scan replaces ~/.codex-lens/report.html. The report contains activity counts and dates, so review before sharing.

No Developer ID signature or notarization. If blocked, on Intel, or while the ZIP is pending, use the source instructions below. For CLI use, the bundled executable is inside Codex Lens.app/Contents/MacOS/CodexLens.

## A 30-second challenge

Open the demo with the default 30-day view. **How large was the biggest tool return on the busiest day?** Select **Inspect peak day**, then sort by **Peak return**.

<details>
<summary>Check your answer</summary>

The five sessions that started on December 14 account for 170,157 uncached input plus output tokens. The largest tool return record on that day is **72,442 bytes**, including JSON overhead. Byte size is a clue for investigation, not a measure of token cost. All figures in this example are synthetic.

</details>

[Tell us where you got stuck](https://github.com/qiann0512-gif/codex-lens/issues/1). If Lens helped you find a session worth investigating, a GitHub star helps others discover it.

## Use your own data

| What you have | What to do |
| --- | --- |
| No logs yet | Explore the synthetic demo without installing anything. |
| A Lens CSV export | Choose **Open Lens CSV**. The tab reads the snapshot locally. |
| Codex session logs | Run the scanner below. Keep raw logs on your device. |

Open **index.html** in a browser for a synthetic demo. To inspect your own sessions, download and unzip this repository, open a terminal in its folder and run:

```sh
python3 lens.py
```

On Windows use `py lens.py`. Python 3.14 is recommended for built-in Zstandard support. With Python 3.9–3.13, install the zstd command for compressed files. No pip dependencies.

The scanner reads `$CODEX_HOME/sessions` (default `~/.codex/sessions`) and opens `~/.codex-lens/report.html`. Run again to refresh the report. Use `--root PATH` for another sessions directory or `--no-open` for a headless system.

## Read the numbers

1. Compare daily, Monday-based weekly and monthly totals. Each file contributes its highest cumulative input + output snapshot to the session start date. Cross-day sessions and inherited history in forks can skew estimates. Missing, unreadable or incompatible files can undercount usage.
2. Cache hit rate is cached input divided by total input. The trend excludes cached input. These figures do not predict your bill or remaining quota.
3. Sort by repeats to review identical tool names and arguments in one file. Polling may be intentional. Peak bytes include JSON encoding overhead.
4. Export CSV for the selected window. The heatmap always covers 90 days.

## Privacy and development

No accounts, telemetry, remote assets or upload endpoints. Tool arguments are hashed in memory only. Reports retain dates and numerical metadata. Review exports before sharing. Report issues with synthetic fixtures only.

Run `python3 -m unittest -v` for scanner and demo checks. MIT © Qiann. Independent project, unaffiliated with OpenAI.

## Help shape the next release

What would you check first after a usage spike? [Join our first 10 testers](https://github.com/qiann0512-gif/codex-lens/issues/1) or answer the optional ¥29 workflow review survey. No payments or orders. Public comments are visible to everyone. Please leave out logs, CSV files, screenshots with private details and contact information.
