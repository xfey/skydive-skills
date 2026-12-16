---
name: autocad-dimension-chains
title: "连续标注、基线标注与折断"
description: "共用原点或串联各段，整理尺寸线间距与交叉处。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["基线间距", "DIMCONTINUE", "DCO", "DBA", "DIMBASELINE", "DIMSPACE", "DIMBREAK", "DIMDLI"]
sources:
  - title: "AutoCAD · DIMCONTINUE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-27CF5248-EECB-4F5E-9A25-39ED399EA1EC.htm"
  - title: "AutoCAD · DIMBASELINE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-19EA3161-D4A0-4280-9707-0A003C5B8A90.htm"
  - title: "AutoCAD · DIMSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-18DF8B02-3E43-4531-ACE0-75FA7161F209.htm"
  - title: "AutoCAD · DIMBREAK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-926915C5-C398-46C6-A5D8-16F0D5791760.htm"
  - title: "AutoCAD for Mac · DIMCONTINUE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-27CF5248-EECB-4F5E-9A25-39ED399EA1EC.htm"
---

# 连续标注、基线标注与折断

`DIMCONTINUE`（`DCO`，Mac **Dimension → Continue**）从上一适用标注的第二条尺寸界线继续。逐个捕捉后续原点。

- 用**选择**在要继续的尺寸界线附近拾取另一条起始标注。**放弃**退回一步。按两次 **Enter** 结束。

- `DIMBASELINE`（`DBA`）从公共原点测量。**DIMSTYLE → 直线 → 基线间距**（`DIMDLI`）设置逐层偏移。

![连续 / 分段 · 基线 / 累计 · 折断 / 交叉](./assets/controls.svg)

- `DIMSPACE` 先选基准标注，再选平行线性标注或共顶点角度标注。输入间距、选**自动**或输入 0 对齐。

- `DIMBREAK` → 选标注 → **自动**在交叉处建立可更新的间隙。**手动**指定两点固定折断位置。**删除**恢复线条。
