---
name: obs-studio-transform-bounds
title: "变换锚点与边框缩放"
description: "计算框内适配、框外覆盖与拉伸比例，再控制框内对齐和裁切。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["变换", "边框类型", "裁剪到边框"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/zh-cn/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
  - title: "OBS Studio 31.0 · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/zh-CN.ini"
---

# 变换锚点与边框缩放

选中源按 **⌘E**（Windows/Linux 用 **Ctrl+E**）打开`变换 > 编辑变换...`。位置决定锚点坐标，边框决定画面如何填入。

1. OBS 31 中选`边框类型`，新面板称为`边界类型`。边框为 W × H、图像为 w × h 时，先算 **x = W/w** 和 **y = H/h**。

2. `等比缩放到框内`（`适应`）取 min(x, y)。16∶9 画面放入 160 × 120 的框后为 160 × 90。`等比缩放到框内，不超过原始大小`还将比例限制在 1 以内。

3. `等比缩放到框外`（`覆盖`）取 max(x, y)。勾选`裁剪到边框`（`裁剪边界`）切除溢出部分。用`边框内对齐方式`（`边界对齐`）决定保留哪侧。

![16∶9 画面在 160 × 120 边框中的适配、覆盖与拉伸](./assets/diagram.svg)

4. `拉伸到边框`（`拉伸`）分别应用 x 和 y，会改变比例。用 **⌘F**（**Ctrl+F**）适配画布，或 **⌘S**（**Ctrl+S**）拉伸到全屏。

5. 精确定位可输入`位置`与`旋转`。**⌘R**（**Ctrl+R**）执行`重置变换`，也会清除场景项的裁剪。
