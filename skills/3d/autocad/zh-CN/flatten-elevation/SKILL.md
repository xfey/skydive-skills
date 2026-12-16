---
name: autocad-flatten-elevation
title: "投影到世界 XY 平面与排查异常 Z 值"
description: "处理俯视假交点，区分标高修改与视图投影。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["标高", "FLATTEN", "DI", "PLAN", "UCS", "DIST"]
sources:
  - title: "AutoCAD · FLATTEN (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-84039380-7A83-4969-9465-73C6C8784C1E.htm"
  - title: "AutoCAD · PLAN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3779DF52-AA24-47D2-B72C-018D4A9011DD.htm"
  - title: "AutoCAD · UCS（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
  - title: "AutoCAD for Mac · FLATTEN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E2744A7-AAB9-4AE9-9614-5697668C3238.htm"
---

# 投影到世界 XY 平面与排查异常 Z 值

查看**特性**（Mac **⌘5**，Windows **Ctrl+1**）。直线有起点 Z 和端点 Z，平面多段线有标高。俯视可能掩盖差异。

- 在世界坐标系下用 `DIST`（`DI`）捕捉两点并查看 Z 增量。实际**交点**不存在时仍可能捕捉到**外观交点**。

- 水平线条可将两端 Z 值或平面对象标高设为 0。厚度是独立的拉伸特性。

![侧视 / Z 不同 · 俯视 / 假交点 · 展平 / Z = 0](./assets/controls.svg)

- 投影到世界 XY 平面时先 `UCS` → **世界**，再 `PLAN` → **世界**。`FLATTEN` 投影到当前视图平面，斜视会改变结果。

- 对选定线条执行 `FLATTEN`（Windows 扩展工具，Mac **Modify → Flatten Objects**）。保留投影边时不删除隐藏线。投影可能改变对象类型。
