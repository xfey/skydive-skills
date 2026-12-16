---
name: autocad-trace-markup
title: "跟踪标记与图形编辑模式"
description: "在反馈覆盖层与主图之间切换编辑目标。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["跟踪", "TRACE", "TRACEFRONT", "TRACEBACK"]
sources:
  - title: "AutoCAD · TRACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D5D7D88B-6C2F-46F9-84F0-FD7B438BDCED.htm"
  - title: "AutoCAD · TRACEFRONT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BA5EED80-4DBB-478E-802B-B1BA933E3FA1.htm"
  - title: "AutoCAD · TRACEBACK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8B2037E1-D1E3-496F-BF67-ACBC4155AE89.htm"
  - title: "AutoCAD for Mac · TRACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D5D7D88B-6C2F-46F9-84F0-FD7B438BDCED.htm"
---

# 跟踪标记与图形编辑模式

Windows 和 Mac 桌面版用 `TRACE` → **新建**创建标记层。**打开**可激活图形中的已有跟踪。

- `TRACEFRONT` 切换为编辑跟踪。主图淡显。在活动跟踪上绘制标记，底层 DWG 图形保持原样。

- `TRACEBACK` 切换为查看跟踪。标记淡显，图形变为可编辑。在此模式下把修订意见落实到实际图形。

![前置 / 标记 · 后置 / 编辑 DWG · 关闭 / 主图](./assets/controls.svg)

- `TRACE` → **删除贡献**移除自己添加到当前跟踪的对象。**删除**针对整条跟踪。可用**重命名**区分各次审阅。

- **闭合**退出当前跟踪。从跟踪选项板重新打开即可单独查看反馈。
