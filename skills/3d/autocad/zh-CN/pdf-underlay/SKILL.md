---
name: autocad-pdf-underlay
title: "PDF 参考底图、捕捉与校准"
description: "参照页面，捕捉矢量特征并按已知跨度校准。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["PDF 参考底图", "PDFATTACH", "DI", "PDFOSNAP", "UOSNAP", "PDFCLIP", "XREF", "DIST", "SCALE", "PDFIMPORT"]
sources:
  - title: "AutoCAD · PDFATTACH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-77D6192C-925B-46A3-8717-240702ED5715.htm"
  - title: "AutoCAD · PDFOSNAP（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9E9F06D1-115B-4966-ABE8-F129AFDB36FB.htm"
  - title: "AutoCAD · UOSNAP（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4D95FB38-58B7-4F32-9F29-FC7EA49EB4E2.htm"
  - title: "AutoCAD · PDFCLIP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-FA342EAF-0D4D-4DA2-81D7-5DCA8DF552EC.htm"
  - title: "AutoCAD for Mac · Use Object Snaps With PDF Underlays"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-0E7ADBEA-2C9C-44F5-B101-09A54786AFC9.htm"
---

# PDF 参考底图、捕捉与校准

`PDFATTACH`（Mac **Insert → PDF Underlay**）链接文件。选择页面、路径类型、插入点、比例与旋转。用 `XREF` 管理重载。

- 启用对象捕捉（**F3**）并设 `PDFOSNAP=1`。`UOSNAP` 统一设置各类参考底图捕捉，改动后应查看 PDF 设置。

- 端点和交点要求可用矢量几何。扫描像素没有精确捕捉点。PDF 坐标可能存在舍入误差。

![矢量 / 捕捉 · 光栅 / 像素 · 参照 / × 2](./assets/controls.svg)

- 用 `DIST`（`DI`）测已知跨度。如不符，用 `SCALE` → 选底图 → 基点 → **参照** → 拾取跨度 → 输入实际长度。

- `PDFCLIP` 限制页面显示。可调底图淡入度与对比度。需要独立 DWG 对象时用 `PDFIMPORT`。
