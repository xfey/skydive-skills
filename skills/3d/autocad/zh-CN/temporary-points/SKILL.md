---
name: autocad-temporary-points
title: "两点的中点、基点偏移与临时追踪"
description: "由独立捕捉点、局部偏移或连续正交距离确定一点。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["两点的中点", "MTP", "TRACKING", "FROM", "M2P", "MID", "TK"]
sources:
  - title: "AutoCAD · MTP（命令修饰符）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-04C9F013-46A3-430E-A085-BF254EA6B1D6.htm"
  - title: "AutoCAD · FROM（命令修饰符）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-0EB8FEA1-4C14-40C6-8254-DB6693DB481C.htm"
  - title: "AutoCAD · TRACKING（命令修饰符）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C689F165-7C9E-4F09-96C3-BCA91DC4297C.htm"
  - title: "AutoCAD · 对象捕捉追踪"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-6FB309A8-2696-4383-8277-950E9E2756A8.htm"
---

# 两点的中点、基点偏移与临时追踪

在**指定点**提示下按 **Shift+右键**或键入命令修饰符。各种方法都向当前命令返回一个点。

- `M2P`（`MTP`）取**两点的中点**。依次捕捉两点，可以来自不同对象。

- 结果为 X、Y、Z 分量各自的平均值。单独用 `MID` 捕捉现有线段或弧段的中点，对圆弧而言两种结果不同。

![两次拾取 / M2P · 一次偏移 / FROM · 逐轴追踪 / TK](./assets/controls.svg)

- `FROM` → 捕捉**基点** → 输入 `@12,-5`。只有偏移后的点传给绘图命令，基点不会成为顶点。MOVE 或 COPY 拖动期间无法使用 FROM。

- `TK`（`TRACKING`）临时启用正交。指定第一个追踪点，沿轴指向，输入距离并按 **Enter**，再沿另一轴重复。

- 在下一点提示下直接按 **Enter** 返回最终位置，不留下辅助线。
