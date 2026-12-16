---
name: obs-studio-compressor-dynamics
title: "压缩器阈值与增益补偿"
description: "计算稳定信号的增益衰减，按语音变化调整压缩起始与释放时间。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["压缩器", "比率", "输出增益"]
sources:
  - title: "Compressor Filter"
    url: "https://obsproject.com/zh-cn/kb/compressor-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 压缩器阈值与增益补偿

压缩会缩小超过阈值的电平变化。比率表示输入每增加多少分贝，输出才增加 1 分贝。

1. 从`混音器`的源菜单打开`滤镜`，添加`压缩器`。`闪避目标`保持`无`，让当前源控制自己的增益。

2. 将`阈值`设在需要压低的强声附近。稳定输入 L 超过阈值 T 时，若`比率`为 R，补偿前输出为 **T + (L−T)/R**。

3. 阈值 −18 dB、比率 4∶1 时，输入 −6 dB 稳定后约为 −15 dB，衰减 9 dB。低于 −18 dB 的稳定信号不受压缩。

![阈值为 −18 dB 时，4∶1 压缩将 −6 dB 降至 −15 dB](./assets/diagram.svg)

4. 缩短`起始时间`可更快捕捉峰值。音节之间背景声起伏时延长`释放`。语音可分别从 6 ms 和 100 ms 起步。

5. `输出增益`会提升整体结果，包括轻声段。示例若加 3 dB，输出变为 −12 dB，同时占用 3 dB 余量。
