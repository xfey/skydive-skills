---
name: kicad-hotkey-editor
title: "命令查找与编辑器快捷键配置"
description: "在当前编辑器查找操作、解决按键冲突并导入旧版绑定。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程管理器", "快捷键列表", "偏好设置", "user.hotkeys", "导入快捷键"]
sources:
  - title: "KiCad 9.0 · 工程管理器 · 快捷键偏好设置"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#快捷键偏好设置"
  - title: "KiCad 9.0 · 原理图编辑器 · 快捷键"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#快捷键"
  - title: "KiCad 9.0 · PCB 编辑器 · 快捷键"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#快捷键"
---

# 命令查找与编辑器快捷键配置

在 KiCad 编辑器按 **⌘F1**（Windows/Linux 为 **Ctrl+F1**）查看快捷键列表。在**设置 → 偏好设置 → 快捷键**编辑绑定。

- 按命令名称**筛选**。通用操作跨工具生效。打开对应编辑器可查看其专属操作，包括默认未绑定的命令。

- **双击**一行并按下新组合键。冲突提示会指出将被替换的原绑定。

![查找操作、绑定按键、user.hotkeys](./assets/controls.svg)

- **上下文**影响按键功能。例如 **V** 在原理图中编辑符号值，在电路板布线时放置过孔。

- 用**导入快捷键**读取旧版 `user.hotkeys` 文件。可在单行右键菜单中撤销修改，无需重置整套快捷键。
