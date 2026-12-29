<img src="logo.svg" width="58" alt="Codex Lens">

# Codex Lens

[Live demo](https://qiann0512-gif.github.io/codex-lens/) · [Download](https://github.com/qiann0512-gif/codex-lens/archive/refs/heads/main.zip) · [Join the first 10 testers](https://github.com/qiann0512-gif/codex-lens/issues/1)

**Try this in 30 seconds.** Choose *Inspect peak day*, sort by *Peak return*, then export the filtered rows. Reopen a Lens CSV in your browser to compare a saved snapshot. The window ends on its latest session date. The overview stays fixed when filtering the table by day. The demo uses synthetic data.

The dashboard is free under MIT. [Vote on a proposed ¥29 workflow review](https://github.com/qiann0512-gif/codex-lens/issues/1). No orders or payments. Never share private logs or reports in public issues.


Find the sessions behind a spike in token usage. View cache hits, repeated tool calls and unusually large tool returns in an offline dashboard.

**English** · [简体中文](README.zh-CN.md) · [Changes](CHANGELOG.md)

## Try it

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
