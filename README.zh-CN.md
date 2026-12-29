# Codex Lens · 本地用量分析

[在线体验](https://qiann0512-gif.github.io/codex-lens/) · [下载源码](https://github.com/qiann0512-gif/codex-lens/archive/refs/heads/main.zip) · [首批 10 位试用者招募](https://github.com/qiann0512-gif/codex-lens/issues/1)

点击「查看高峰日」，按「最大返回」排序，再导出筛选后的 CSV。点击热力图可切换会话日期，顶部概览保持不变。打开已有 Lens CSV 可在浏览器本地查看快照，截止日取文件中的最新会话日期。

仪表盘免费开源。[参与 29 元单次工作流诊断意向调查](https://github.com/qiann0512-gif/codex-lens/issues/1)。不接单、不收款。请勿在公开评论区提交私人日志或报表。


[English](README.md) · 简体中文

打开 index.html 即可体验模拟数据。要查看自己的用量，请下载并解压项目，在项目目录运行：

```sh
python3 lens.py
```

Windows 使用 `py lens.py`。建议使用 Python 3.14。Python 3.9 至 3.13 读取压缩日志还需要 zstd 命令。无需安装 pip 包。

默认读取 ~/.codex/sessions，支持 CODEX_HOME 环境变量与 `--root 路径`。报告位于 ~/.codex-lens/report.html，重新运行即可刷新。使用 `--no-open` 仅生成文件。

## 如何定位用量变化

1. 切换 7、30、90 天窗口，比较每日、每周或每月的未缓存输入加输出。每周从周一开始，热力图固定显示 90 天。
2. 输入缓存命中率为缓存输入除以总输入。每份日志取输入与输出之和最高的累计快照，归入会话开始日。跨日任务和分支继承可能造成偏差，缺失文件或异常行可能导致低估。请检查页脚扫描摘要。结果不能用于计费或推算剩余额度。
3. 按重复调用排序，检查同一文件内工具名和参数一致的调用。轮询也会计入。最大返回记录字节数包含 JSON 编码开销。
4. CSV 仅导出当前窗口。程序在内存中计算参数摘要，报告只保留日期及数字。对外分享前请检查这些信息，反馈问题请使用虚构样例。

运行 `python3 -m unittest -v` 进行测试。MIT 许可，作者 Qiann。独立项目，与 OpenAI 无隶属关系。
