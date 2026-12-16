---
name: autocad-viewport-scale
title: "视口比例与显示锁定"
description: "指定准确的图纸与模型比例，定位视图并锁定缩放。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["显示锁定", "MVIEW", "PS", "CANNOSCALE", "ZOOM", "PSPACE"]
sources:
  - title: "AutoCAD · MVIEW（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD · 锁定布局视口比例的步骤"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-F9A37755-68A8-489D-B508-253EDD88F356.htm"
  - title: "AutoCAD · 您尝试过吗：预缩放布局视口"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-645754CB-7CF4-418F-8FA3-43E54AACD692.htm"
  - title: "AutoCAD · CANNOSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C7111BEE-76AA-481D-AC51-8600A31FA23A.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
---

# 视口比例与显示锁定

在图纸空间选择视口边框，打开特性（Mac **⌘5**，Windows **Ctrl+1**）。构图时将**显示锁定**设为否。

- 选择**标准比例**，或按图纸单位数除以模型单位数填写**自定义比例**。两空间均为毫米时，1:50 对应 0.02。

- 模型单位为米、图纸为毫米时，1:50 的因子为 1000/50 = 20。视口比例承担换算，模型保持实际大小。

![1:100 / 0.01 · 1:50 / 0.02 · 锁定视图](./assets/controls.svg)

- 在未锁视口内用 `ZOOM` → `1/50XP` 设置同单位下的 1:50。平移居中，避免滚轮缩放。注释性内容需匹配注释比例。

- `PSPACE`（`PS`） → 选边框 → **显示锁定 → 是**，或使用状态栏锁。此时缩放作用于布局，图纸空间夹点仍能调整边框。
