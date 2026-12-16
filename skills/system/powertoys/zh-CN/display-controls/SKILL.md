---
name: powertoys-display-controls
title: "用 Power Display 调整显示器亮度与输入源"
description: "联动指定显示器，调整滚轮步长，并排查缺失的显示器控件。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["Power Display 显示器控制", "DDC/CI", "联动亮度"]
sources:
  - title: "Power Display 显示器控制 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/power-display"
  - title: "PowerDisplayProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/PowerDisplayProperties.cs"
---

# 用 Power Display 调整显示器亮度与输入源

联动指定显示器，调整滚轮步长，并排查缺失的显示器控件。

1. 在 **PowerToys 设置 > Power Display** 启用并确认 DDC/CI 检测。按 **Win+Ctrl+Shift+P**，使用识别按钮对照显示器编号。

2. 按显示器启用对比度、音量、旋转或输入源。可用控件取决于设备报告的能力。切到无信号输入后可能需要用显示器实体键切回。

3. 有两台支持的显示器时启用亮度联动。展开各显示器设置，将需要独立滑块的设备排除在联动范围外。

![浮出面板 — Win+Ctrl+Shift+P → 联动组 — 共用滑块 → 托盘滚轮 — 步长 5](./assets/diagram.svg)

4. 显示托盘图标，并选择滚轮调整主屏或所有显示器。**鼠标滚轮增量**默认为 5，也影响滑块步长。

5. 热插拔检测过早时可增加显示器刷新延迟。最大兼容模式会探测更多功能，可能短暂中断信号。唤醒后等重新扫描完成再调节。
