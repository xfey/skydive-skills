---
name: powertoys-mouse-jump
title: "用鼠标跳转定位到指定点或显示器"
description: "从预览精确选择落点，或用键盘把指针移到屏幕中央。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "鼠标跳转", "缩略图大小"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
  - title: "MouseJumpProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/MouseJumpProperties.cs"
---

# 用鼠标跳转定位到指定点或显示器

从预览精确选择落点，或用键盘把指针移到屏幕中央。

1. 打开 **PowerToys 设置 > 鼠标实用工具 > 鼠标跳转（Mouse Jump）**，按 **Win+Shift+D** 显示桌面总览。

2. 在显示器缩略图内单击目标相对位置。指针会跳到桌面中的对应点。

3. 在 WinUI 3 预览中按 **1–9** 或对应小键盘数字，跳到指定编号显示器中心。**P** 选择主屏。

![打开 — Win + Shift + D → 单击 — 精确落点 → 数字键 — 显示器中心](./assets/diagram.svg)

4. 用 **←/→** 轮换屏幕，**Home/End** 选择首屏或末屏。键盘定位的落点为中心。

5. 在**缩略图大小**限制预览尺寸，初始上限为 1600 × 1200 像素。在**外观**复制样式到自定义后，可调整边框样式与厚度。
