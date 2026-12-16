---
name: autocad-align-pairs
title: "ALIGN 点对与可选缩放"
description: "用锚点、有向跨度或第三个平面参照对齐几何对象。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["点对", "ALIGN", "AL"]
sources:
  - title: "AutoCAD · ALIGN（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D0FA10D5-76EE-4B80-A285-43C7F39916DB.htm"
  - title: "AutoCAD for Mac · ALIGN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C377D6FE-683E-4007-B06C-8FBBB1308E67.htm"
---

# ALIGN 点对与可选缩放

`ALIGN`（`AL`）位于 Windows **常用 → 修改 → 对齐**，Mac **Modify → 3D Operations → Align**。选择要移动的对象并按 **Enter**。

- 交替拾取源点和目标点。在移动对象上捕捉 S1，再在目标上捕捉 D1。此时按 **Enter** 只将 S1 平移到 D1。

- 继续指定 S2、D2，使 S1→S2 与 D1→D2 同向。提示第三源点时按 **Enter** 完成两对点对齐。

![一对 / 移动 · 两对 / 旋转与缩放 · 三对 / 定向](./assets/controls.svg)

- 回答**否**保持大小。选**是**按目标跨度除以源跨度缩放，共面对齐时两端都重合。

- 三维定向时给出偏离首轴的 S3、D3。它们所在的侧面决定绕该轴的旋转。三对点时不提示缩放。
