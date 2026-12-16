---
name: raycast-menu-items
title: "搜索前台 App 的菜单命令"
description: "保留文稿选区，直接按名称执行深层菜单中的操作。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Search Menu Bar Items", "Search Menu Items", "Accessibility", "搜索计算"]
sources:
  - title: "Navigation · Raycast Manual"
    url: "https://manual.raycast.com/navigation"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# 搜索前台 App 的菜单命令

保留文稿选区，直接按名称执行深层菜单中的操作。

1. 先激活目标窗口，选中要处理的单元格、文字或对象。

2. 在 Raycast 运行 **Search Menu Bar Items**。列表来自当前前台 App 的菜单栏，也包含子菜单。

3. 按提示在「系统设置 → 隐私与安全性 → 辅助功能」允许 Raycast 访问。macOS 27 对应的英文项目为 **Device Control and Data Access**。

![Frontmost app → 读取前台 App 菜单 · Export as PDF → 按实际菜单名匹配 · ↩ → 在焦点窗口中执行](./assets/diagram.svg)

4. 输入目标 App 实际显示的菜单文字，例如 `Export as PDF`。如果该 App 的菜单是中文，就搜「导出为 PDF」等中文名称。

5. 选中匹配项后按 `↩`。灰色项目反映 App 当前状态，需要回到文稿调整选区才能执行。

6. 在主搜索选中这条 Raycast 命令，用 `⌘K → Configure Command → Set Hotkey` 绑定快捷键。切换 App 后，同一按键会搜索新 App 的菜单。
