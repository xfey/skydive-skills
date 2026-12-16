---
name: powertoys-cursor-wrap
title: "按方向和修饰键限制 CursorWrap 环绕"
description: "让指针从桌面对边出现，同时保留正常拖动和单屏操作方式。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "CursorWrap", "屏幕边缘"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
  - title: "CursorWrapProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/CursorWrapProperties.cs"
---

# 按方向和修饰键限制 CursorWrap 环绕

让指针从桌面对边出现，同时保留正常拖动和单屏操作方式。

1. 启用 **PowerToys 设置 > 鼠标实用工具 > CursorWrap**。**Win+Alt+U** 切换环绕。启动时自动激活可省去每次手动切换。

2. 在环绕模式中选仅水平，让指针在左右边缘间穿越，或选仅垂直，在上下边缘间穿越。也可同时启用两个方向。

3. 将环绕激活条件设为始终、按住 Ctrl 或按住 Shift。需要修饰键时，在到达边缘前按住该键。

![切换 — Win + Alt + U → 触发条件 — 按住 Ctrl → 水平环绕 — 右边缘 → 左边缘](./assets/diagram.svg)

4. 选中拖动时禁用环绕，便可将文件或窗口拖到屏幕边缘并停留。

5. 启用单显示器时禁用环绕，断开外接屏幕后即可暂停环绕并保留已选方向。
