---
name: kicad-interactive-router
title: "交互布线模式与走线走向"
description: "指定布线器如何处理障碍物并控制转角首段走向。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "交互布线", "高亮碰撞", "推挤", "绕走"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#routing-tracks"
  - title: "KiCad 9.0 · PCB 编辑器 · 交互式布线设置"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#interactive-router-settings"
  - title: "KiCad 9.0 · PCB 编辑器 · 布线形态"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#track-posture"
---

# 交互布线模式与走线走向

在焊盘、过孔或走线上按 **X** 使用**布线 → 布线(单端)**。在**布线 → 交互布线设置**选择碰撞处理方式。

- **高亮碰撞**跟随光标并标出冲突。**推挤**在保持间距的同时移动可动走线，锁定对象限制可用路径。

- **绕走**绕开现有铜箔，保持原走线位置。通道堵塞时走线可能在到达光标前停止。

![高亮碰撞、推挤、绕走](./assets/controls.svg)

- 45° 布线中按 **/** 切换先直后斜或先斜后直。单击或按 **Enter** 固定走线，按 **Backspace** 回退上一步。

- **End** 固定预览段并结束。**Esc** 放弃预览，保留先前固定段。按 **W** 和 **Shift+W** 切换预设线宽。
