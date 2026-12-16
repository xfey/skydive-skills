---
name: raycast-custom-window
title: "自定义留边最大化命令"
description: "用百分比居中留边，或锚定固定尺寸并微调偏移。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Create Command", "Almost Maximize", "Offset", "Pro", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Window Management · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/window-management"
---

# 自定义留边最大化命令

用百分比居中留边，或锚定固定尺寸并微调偏移。

1. 在 **Settings → Window Management** 用 **Create Command** 新建 Pro 自定义窗口命令。可命名为 `Almost Maximize`，以后直接搜此名称。

2. 也可在主搜索选中 **Left Half** 等固定位置命令，按 `⌘K` 选 **Duplicate Command**，用现有参数预填表单。

3. 选择中心锚点，宽高均设为相对值 `90%`。偏移为零时，每个方向余下的 10% 平分到两边，各留 5%。

![90% × 90% → 中心锚点 · Offset X = −5% → 向左偏移 · Offset Y = +5% → 向下偏移](./assets/diagram.svg)

4. 跨屏时若希望尺寸数值固定，用绝对点数。选百分比则随显示器大小调整。

5. **Offset X** 或 **Y** 可设为 `−100%` 至 `+100%`，负值向左或向上移动。自定义命令不套用窗口间距，留边要在尺寸里计算。

6. 保存后在主搜索找到新名称，用 `⌘K → Configure Command → Set Hotkey` 绑定快捷键。运行 **Restore** 可还原焦点窗口。
