---
name: autocad-orbit-styles
title: "受约束动态观察、ViewCube 与视觉样式"
description: "调整三维观察方向与单个视口中的边线显示。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ViewCube", "3DORBIT", "ORBIT", "CUBE", "VS", "VSCURRENT", "NAVVCUBE", "UCS"]
sources:
  - title: "AutoCAD · 3DORBIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-85CE824C-0AF4-4890-8487-ADBC92BF08F1.htm"
  - title: "AutoCAD · VSCURRENT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-7990D01B-F913-497A-8623-631646AF135B.htm"
  - title: "AutoCAD · 关于 ViewCube"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E6D3896C-AF39-4F5C-A57C-CACE2A1117F9.htm"
  - title: "AutoCAD for Mac · NAVVCUBE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-3889B35C-790A-4C95-9DF2-174CB956D227.htm"
  - title: "AutoCAD for Mac · 3DORBIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-85CE824C-0AF4-4890-8487-ADBC92BF08F1.htm"
---

# 受约束动态观察、ViewCube 与视觉样式

`3DORBIT`（`ORBIT`，Mac **View → Orbit → Constrained Orbit**）旋转视图。按住 **Shift** 与鼠标滚轮拖动可临时动态观察。

- 先选择对象可限制观察期间显示的内容。水平或垂直拖动，释放后按 **Esc** 结束命令。

- `NAVVCUBE`（`CUBE`）控制 **ViewCube**（Mac **View → ViewCube → On**）。点面切到主视向，点棱沿双轴方向观察，点角切到等轴测方向。

![线框 · 消隐 · 带边缘着色](./assets/controls.svg)

- 用视口视觉样式控件或 `VSCURRENT`（`VS`）。**二维线框**显示线条，**消隐**抑制遮挡边，**带边缘着色**保留可见轮廓。

- **X 射线**可查看内部重叠，**真实**显示已指定材质。这些是视图设置。更改绘图平面需用 `UCS`。
