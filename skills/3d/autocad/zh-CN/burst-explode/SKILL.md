---
name: autocad-burst-explode
title: "带属性块的 BURST 与 EXPLODE"
description: "将显示的属性值保留为文字，或还原为定义对象。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["属性转文字", "BURST", "X", "EXPLODE", "EATTEDIT", "BEDIT"]
sources:
  - title: "AutoCAD · BURST (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8B576DFE-377C-408C-B6BE-672EE46AEED2.htm"
  - title: "AutoCAD · EXPLODE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E98BCEF4-DED6-48A6-87EB-10FE87188083.htm"
  - title: "AutoCAD for Mac · BURST (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0FD823D5-9AB8-4CE6-99D5-F75DED7B7C59.htm"
  - title: "AutoCAD for Mac · EXPLODE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B38FD713-AD2F-4D9E-AD68-60E3F7E32D88.htm"
---

# 带属性块的 BURST 与 EXPLODE

`EXPLODE`（`X`）位于**常用 → 修改 → 分解**，将块参照拆成构件。共享定义和其他参照保留。

- 普通分解丢失实例属性值并恢复属性定义。原来显示实例值的位置可能显示标记。

- `BURST`（Mac **Tools → Express Tools → Explode Attributes to Text**）在分解时将属性值转换成文字对象。

![参照 / ID = 07 · 分解 / 标记 · BURST / 文字](./assets/controls.svg)

- 转换的文字采用原属性定义的图层和样式。Windows 的 BURST 将其他构件置于块所在层。

- 两种结果都无法再对原参照运行 `EATTEDIT`。要保留参照联动并修改几何对象，应使用 `BEDIT`。

- 普通分解失败时查看块定义中的**允许分解**。分解一层后仍可能保留嵌套块。
