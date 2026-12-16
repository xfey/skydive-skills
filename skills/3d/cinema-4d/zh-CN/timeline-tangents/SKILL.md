---
name: cinema-4d-timeline-tangents
title: "摄影表时序与函数曲线切线"
description: "先成组调整关键帧时序，再控制各帧前后的速度变化。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["摄影表", "自动相切", "断开切线"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · F-Curves"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/10617.html"
  - title: "Cinema 4D 2026 · Value Key · Key properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/CKVALUE-ID_VKEY_PROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 摄影表时序与函数曲线切线

先成组调整关键帧时序，再控制各帧前后的速度变化。

- 按 **⇧F3** 打开时间线。在摄影表选整列关键帧并水平拖动，保持各通道同步。**Tab** 切到函数曲线，**S** 框显选中部分。

- 横向距离是时间，纵向距离是数值变化，斜率代表速度。线性保持恒速，步幅插值保持数值直至下一帧键。

![摄影表 (⇧F3 · Tab) · 自动相切 (A · 加权相切) · 断开切线 (B · 独立调节)](./assets/controls.svg)

- 样条关键帧按 **A** 自动相切。开启加权相切，手柄长度随相邻关键帧间距变化。在曲线编辑器按 **C** 限制过冲。

- 按 **B** 断开切线联动。**0** 让手柄水平，斜率归零。**L** 把手柄长度缩为零，可形成尖角。快捷键需在时间线内使用。
