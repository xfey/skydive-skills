---
name: capture-one-levels
title: "自动色阶、通道模式与输出范围"
description: "色阶下方滑块定义输入区间，上方两端指定映射后的输出值。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["色阶", "自动色阶", "目标色阶", "通道模式", "Levels", "Auto Levels", "Target Levels", "Channel Mode"]
sources:
  - title: "Setting Levels mode"
    url: "https://support.captureone.com/hc/en-us/articles/360002610958-Setting-Levels-mode"
  - title: "Auto adjusting brightness and contrast in the Levels tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002611678-Auto-adjusting-brightness-and-contrast-in-the-Levels-tool"
  - title: "Capture One Preferences/Settings: The Exposure tab"
    url: "https://support.captureone.com/hc/en-us/articles/360002487818-Capture-One-Preferences-Settings-The-Exposure-tab"
  - title: "Adjusting output levels"
    url: "https://support.captureone.com/hc/en-us/articles/360002603497-Adjusting-output-levels"
---

# 自动色阶、通道模式与输出范围

色阶下方滑块定义输入区间，上方两端指定映射后的输出值。

1. 打开**色阶 > … > 首选项 > 曝光**。自动色阶和吸管可选 **RGB** 共用端点，或选独立通道校正偏色。

2. 用**目标色阶**设输出端点，用**自动色阶剪切阈值**决定舍弃量。两端默认各 0.10% 像素，降低可保留更多极端色调。

![输入 (黑场 · 中间调 · 白场) · 通道模式 (RGB 或分通道) · 输出 (0–255 → 8–245)](./assets/controls.svg)

3. 点色阶标题栏的 **A**。手动时切换通道页，把下方端点拖向直方图，用中间滑块重分配中间调。

4. 压缩输出时可将上方黑场提至 **8**，白场降至 **245**。只在单通道操作会给阴影或高光着色。
