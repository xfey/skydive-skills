---
name: cinema-4d-track-cycles
title: "关键帧前后的轨迹外推"
description: "让已完成的动画区间从头重播、往返播放或逐次累加位移。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["轨迹属性", "重复", "振荡", "偏移重复"]
sources:
  - title: "Cinema 4D 2026 · Track · Track Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CTBASE-ID_CTRACK_PROPERTIES.html"
  - title: "Cinema 4D 2026 · F-Curves"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/10617.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 关键帧前后的轨迹外推

让已完成的动画区间从头重播、往返播放或逐次累加位移。

- 按 **⇧F3** 打开时间线，选参数轨迹名称而非关键帧。在轨迹属性分别设置之前和之后。恒定保持端值，继续则沿端点切线延伸。

- **重复**回到起始值。统一首尾数值可消除跳变，切线斜率也相同则速度连续。

![重复 (0 → 10 · 0 → 10) · 振荡 (0 → 10 → 0) · 偏移重复 (0 → 10 → 20)](./assets/controls.svg)

- **振荡**在时间上镜像相邻周期。将转折处切线拉平可平顺换向。**偏移重复**每轮叠加末值减初值的差。

- 关键帧为 2 → 12 时，下个偏移周期为 12 → 22。重复次数设 0 表示无限循环。只让一轴累加时，分别设置 X、Y、Z 轨迹。
