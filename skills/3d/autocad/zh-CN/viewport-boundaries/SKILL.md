---
name: autocad-viewport-boundaries
title: "矩形、多边形与剪裁视口"
description: "创建异形布局窗口或重定义已有视口边界。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["布局视口", "MVIEW", "MV", "VPCLIP"]
sources:
  - title: "AutoCAD · MVIEW（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD · VPCLIP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D5FD4D1A-5785-4A8E-B0D1-D12079C0A4FF.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
  - title: "AutoCAD for Mac · VPCLIP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D5FD4D1A-5785-4A8E-B0D1-D12079C0A4FF.htm"
---

# 矩形、多边形与剪裁视口

在布局图纸空间运行 `MVIEW`（`MV`），Windows 可用**布局 → 布局视口 → 矩形**。两个对角点确定边框。

- **多边形**依次绘制直线段或圆弧段。用**闭合**完成。**对象**转换图纸空间内现有的圆或闭合多段线。

- `VPCLIP` → 选视口 → 拾取闭合剪裁对象或选**多边形**。新轮廓替换原剪裁边界并保留视口特性。

![两个角点 · 对象 / 圆 · 剪裁 / 多边形](./assets/controls.svg)

- 非矩形视口有关联边界对象。用边界夹点调整形状，设比例和显示锁定时选择视口本身。

- `VPCLIP` → **删除**恢复矩形视口。将边框放在不打印图层上，出图时保留模型内容并隐藏轮廓。
