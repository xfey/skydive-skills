---
name: audacity-noise-gate
title: "噪声门阈值与开合时间"
description: "设定声音间隙的关门阈值、衰减量、保持时间与声道联动。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["噪声门", "分析噪声电平", "立体声链接"]
sources:
  - title: "Audacity Manual · Noise Gate"
    url: "https://manual.audacityteam.org/man/noise_gate.html"
  - title: "Audacity Manual · Noise Reduction"
    url: "https://manual.audacityteam.org/man/noise_reduction.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 噪声门阈值与开合时间

噪声门衰减安静间隙。开门时，与强信号同时出现的噪声仍会通过。

1. 选取开头至少半秒只有底噪的片段。打开 `效果器 > 噪音移除与修复 > 噪声门`。

2. 在 `选择函数` 下运行 `分析噪声电平`。记下建议阈值，选完整目标区域，重开并切至 `门` 模式。

3. 把 `噪音门阈值 (dB)` 设在底噪与最弱有效信号之间。`电平降值 (dB)` 取 −12 可保留部分环境声。

![阈值 低于阈值则关闭，保持与衰减 延后回落，输出 间隙衰减](./assets/diagram.svg)

4. `上升（ms）` 控制开门时间。增大 `持续（ms）` 可跨过短暂低谷，增大 `衰减（ms）` 可在保持结束后缓慢关门。

5. 选 `链接立体声轨` 让两侧增益同步变化。单侧越过阈值时，独立开门可能使声像偏移。
