# Codex Lens · 本地用量分析

**1.3.0** · 同一会话中，工具和参数相同、相邻且间隔不超过 60 秒的调用计为连续重复。其余时间有效的重复计为间隔重复。时间缺失、倒序或旧版 CSV 中的重复归为未分类。仅凭次数无法判断失败或浪费。

**哪次 Codex 会话用掉了最多的 Token？** 从用量高峰查到具体会话，看看有没有反复执行的操作或过大的工具返回。免费开源，支持中英文。

[**30 秒互动挑战**](https://qiann0512-gif.github.io/codex-lens/tour.html#zh) · [**在线体验**](https://qiann0512-gif.github.io/codex-lens/) · [下载 源码](https://github.com/qiann0512-gif/codex-lens/archive/refs/heads/main.zip) · [English](README.md) · [更新记录](CHANGELOG.md)

[![30 天、65 个模拟会话的用量趋势，12 月 14 日达到峰值](usage-preview.svg)](https://qiann0512-gif.github.io/codex-lens/)

## 本地诊断与年度回顾

重新运行扫描器可读取近 366 天记录。「保存诊断报告」按当前筛选导出文本。「年回顾 PNG」统计快照截止日所在自然年的所有可用会话，不受当前筛选影响。文件缺失和部分 CSV 会使统计不完整。分享前请检查日期和用量。

[桌面版下载](https://github.com/qiann0512-gif/codex-lens/releases) · 请核对架构和 SHA256SUMS.txt。Windows x64 解压后运行 CodexLens.exe。

### Mac 应用 · 1.3.1

适用于 macOS 13 及以上的苹果芯片 Mac。解压 CodexLens-macOS-arm64.zip，打开 Codex Lens.app，点击「扫描并打开」。自定义路径请选包含年份子目录的 sessions 文件夹。通过 Finder 启动时可能读不到终端设置的 CODEX_HOME。空扫描保留上次报告，成功扫描会覆盖 ~/.codex-lens/report.html。报告包含活动日期和统计数据，分享前请检查。

应用没有开发者 ID 签名或苹果公证。若系统拦截、使用 Intel Mac 或下载页暂时没有新版，请用下方源码方式。命令行程序保留在 Codex Lens.app/Contents/MacOS/CodexLens。

## 30 秒挑战

打开演示，点「中文」，保留默认的 30 天窗口。**用量最高的那天，最大的一条工具返回记录有多少字节？** 点「查看高峰日」，再按「最大返回」排序。

<details>
<summary>查看答案</summary>

12 月 14 日开始的 5 个会话，未缓存输入与输出合计 170,157 个 Token。当天最大的工具返回记录为 **72,442 字节**，包含 JSON 编码开销。字节数可以用来排查大文件，无法直接折算为费用。以上均为模拟数据。

</details>

[告诉我们你卡在哪一步](https://github.com/qiann0512-gif/codex-lens/issues/1)。如果它帮你找到了值得排查的会话，欢迎在 GitHub 点个 Star。

## 如何使用自己的数据

| 手头的资料 | 操作 |
| --- | --- |
| 暂无日志 | 直接体验模拟数据，无需安装。 |
| Lens 导出的 CSV | 点击「打开 Lens CSV」，浏览器在本地读取快照。 |
| 原始 Codex 日志 | 在电脑上运行下方扫描器，原始日志留在本机。 |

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

## 参与下一版设计

[首批 10 位体验者招募与 29 元单次工作流诊断意向调查](https://github.com/qiann0512-gif/codex-lens/issues/1)。定价问题选答，不接单、不收费。评论公开，请勿提交日志、报表、私人截图或联系方式。
