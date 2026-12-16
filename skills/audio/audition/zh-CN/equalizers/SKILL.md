---
name: audition-equalizers
title: "参数均衡器频段与 FFT 滤波器曲线"
description: "设置高低通、搁架及钟形带宽，或绘制不规则频率响应。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["参数均衡器", "FFT 滤波器", "高通", "Q"]
sources:
  - title: "使用 Adobe Audition 的滤波器和均衡器效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/filter-equalizer-effects.html"
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# 参数均衡器频段与 FFT 滤波器曲线

横轴为频率，纵轴为增益。搁架在目标增益处趋于水平，高低通则继续衰减。

1. 打开`效果 > 滤波器和 EQ > 参数均衡器`。开启 **HP** 或 **LP**，设截止频率和每倍频程衰减分贝数。高通削低端，低通削高端。

2. 用 **L** 与 **H** 调低频和高频搁架。将斜率从每倍频程 6 dB 切到 12 dB 可收紧过渡。

![高通 · 低通 · 保留中间频带 · Q 与宽度 · Q 越高，衰减越窄 · FFT 滤波器 · 自定义曲线](./assets/diagram.svg)

3. 开启 **1–5** 频段。横拖调**频率**，纵拖调**增益**。**恒定 Q** 使带宽随中心频率变化，**恒定宽度**固定 Hz 跨度。

4. 一般塑形可试 **Q** 1–10。要单听一个频带，可在多频段压缩器设对应分频点并点**独奏**，随后旁路压缩器，在全频中比较均衡衰减。

5. 不规则的多处衰减可选`滤波器和 EQ > FFT 滤波器`。添加控制点，开启**样条曲线**平滑拐角。增大 **FFT 大小**可细分频带，但时间细节会减少。
