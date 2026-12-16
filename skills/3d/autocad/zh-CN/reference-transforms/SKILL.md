---
name: autocad-reference-transforms
title: "参照缩放与参照旋转"
description: "将实测跨度或方向映射到目标长度或方位。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["参照", "SCALE", "SC", "RO", "ROTATE"]
sources:
  - title: "AutoCAD · SCALE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D4E17E51-5000-4AB6-8D6A-6D2AB4863C75.htm"
  - title: "AutoCAD · ROTATE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1C265537-FBAC-48D5-B448-B72E777071E5.htm"
  - title: "AutoCAD · 按参照旋转和缩放对象"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-D988658E-0A92-4353-B614-6C30CF6281A2.htm"
  - title: "AutoCAD for Mac · ROTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-A28E361A-9A15-4DC6-BDDB-F543982AF6A8.htm"
---

# 参照缩放与参照旋转

`SCALE`（`SC`）和 `ROTATE`（`RO`）位于**常用 → 修改**（Mac **Modify**）。选择对象，按 **Enter**，再捕捉固定基点。

- 普通缩放输入正比例因子。已知最终尺寸时选**参照**（`R`），拾取当前跨度两端。

- 输入新长度。原长 80、目标 100 时，以基点为中心按 100/80 = 1.25 等比缩放。

![缩放 / 80 → 100 · 旋转 / 35° → 90°](./assets/controls.svg)

- 旋转时 `R` 接受原角度或依次拾取的两点。输入新的绝对角度。35° 改为 90° 实际旋转 +55°。

- 新值提示下选**点**可在远离支点处拾取目标跨度或方向。角度点对顺序颠倒会反向 180°。

- 需保留原对象时，在**参照**之前选**复制**。
