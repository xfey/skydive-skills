---
name: autocad-ucs-plan
title: "UCS 轴向、命名坐标系与平面视图"
description: "分别控制绘图平面与观察方向，并按视口保存坐标系。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["用户坐标系", "UCS", "PLAN", "UCSFOLLOW", "UCSVP"]
sources:
  - title: "AutoCAD · UCS（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
  - title: "AutoCAD · PLAN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3779DF52-AA24-47D2-B72C-018D4A9011DD.htm"
  - title: "AutoCAD · UCSFOLLOW（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C07B8F08-8854-4A84-94A6-98C5B9A2522A.htm"
  - title: "AutoCAD · UCSVP（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F71044DB-48DE-4D02-89E4-B1C2BC4C64A0.htm"
  - title: "AutoCAD for Mac · UCS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0BE49DA1-B323-4758-B49B-4C497D194C7A.htm"
---

# UCS 轴向、命名坐标系与平面视图

`UCS` 设置用户坐标系。XY 平面控制二维输入，Z 正向确定旋转轴。现有对象的世界坐标保持不变。

- 依次指定新原点、X 轴正向上的点和 XY 平面内 Y 正向一侧的点。指定原点后按 **Enter** 可保持轴向。

- **对象**按选取几何对象定向，**面**对齐实体面，**Z** 在当前平面内旋转坐标轴。

![世界坐标轴 · UCS / 对象 · PLAN / 当前](./assets/controls.svg)

- `UCS` → **已命名 → 保存**记录坐标系。**上一个**退回前一坐标系，**世界**恢复 WCS。

- `PLAN` → **当前 UCS** 沿新 Z 轴俯视。`PLAN` → **世界**仅重置视图。两者都复位时先 `UCS` → `W`，再 `PLAN` → `W`。

- `UCSFOLLOW=1` 使该模型视口随 UCS 变化生成平面视图，0 保持视图。`UCSVP=1` 在视口中独立保存 UCS。
