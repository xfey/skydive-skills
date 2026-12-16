---
name: autocad-offset-options
title: "偏移距离、通过点与转角连接"
description: "生成平行曲线，控制目标图层与转角处理。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["通过", "OFFSET", "O", "OFFSETGAPTYPE"]
sources:
  - title: "AutoCAD · OFFSET（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C0E4246D-C420-42BD-A6FC-8B1852EFD005.htm"
  - title: "AutoCAD · OFFSETGAPTYPE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EB2A74E1-E6C8-4690-9658-7F731AB7FD84.htm"
  - title: "AutoCAD for Mac · OFFSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B2A33806-359B-4190-9EF8-B17BAC6F3094.htm"
---

# 偏移距离、通过点与转角连接

`OFFSET`（`O`）位于**常用 → 修改 → 偏移**（Mac **Modify → Offset**）。可输入距离或用两点定距。

- 选择一个对象，再单击目标侧。偏移圆保持同心。向内偏移可能使小圆弧或窄处消失。

- **通过**代替固定间距。先选源对象，再捕捉新曲线必须经过的点。

![延伸 / 0 · 圆角 / 1 · 倒角 / 2](./assets/controls.svg)

- **多个**从上次结果继续偏移。**放弃**撤回上一次偏移并保留命令。

- 初始提示下选**图层 → 源**或**当前**。**删除 → 是**在偏移后删除源对象。

- `OFFSETGAPTYPE` 控制多段线转角间隙。0 延伸相交，1 以偏移距离为半径倒圆角，2 倒角。
