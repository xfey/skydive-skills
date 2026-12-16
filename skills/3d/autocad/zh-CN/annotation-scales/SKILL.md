---
name: autocad-annotation-scales
title: "注释性尺寸、比例列表与可见性"
description: "保持打印大小一致，定位视口中注释消失的原因。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["注释性", "CANNOSCALE", "OBJECTSCALE", "ANNOAUTOSCALE", "ANNOALLVISIBLE", "Annotative"]
sources:
  - title: "AutoCAD · CANNOSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-C7111BEE-76AA-481D-AC51-8600A31FA23A.htm"
  - title: "AutoCAD · OBJECTSCALE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-96A4233D-438F-467C-A259-7B249C89950E.htm"
  - title: "AutoCAD · ANNOAUTOSCALE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-15AC894C-4B21-4543-AD86-F86C8BFAC6E6.htm"
  - title: "AutoCAD · ANNOALLVISIBLE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D8E50F6F-FB71-4A20-A3B9-7701C0518B81.htm"
  - title: "AutoCAD · 关于注释缩放"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4F448A62-A99E-4AB5-AE50-9EAAC0485283.htm"
---

# 注释性尺寸、比例列表与可见性

在模型空间或活动布局视口的状态栏设置**注释比例**（`CANNOSCALE`）。通常使其与视口比例一致以得到目标图纸大小。

- 在文字样式、标注样式、图案填充选项或块定义上启用**注释性**。新对象得到当前比例的比例表达。

- 模型和图纸均用毫米时，图纸字高 2.5 mm 在 1:50 下对应 125 个模型单位，在 1:100 下对应 250。只需输入图纸高度。

![1:50 / 125 单位 · 1:100 / 250 单位 · 图纸 / 2.5 mm](./assets/controls.svg)

- `OBJECTSCALE` → 选注释性对象 → **添加**或**删除**支持的比例。先切换比例，再拖动夹点调整该比例表达的位置。

- `ANNOALLVISIBLE=0` 只显示比例匹配的对象。设为 1 找回缺失对象，再添加所需比例。模型和各布局分别保存可见性设置。

- `ANNOAUTOSCALE=4` 为所有支持原比例的注释性对象添加新比例。默认 −4 暂停自动添加并保留设置。
