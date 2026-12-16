---
name: powerpoint-remove-background
title: "删除背景与抠图边缘修正"
description: "用保留和删除标记修正 PowerPoint 自动识别的前景。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [删除背景, 标记要保留的区域, 标记要删除的区域, PNG]
sources:
  - title: "删除 Office 中图片的背景 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/remove-the-background-of-a-picture-in-office"
  - title: "在 Office 中裁剪图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/crop-a-picture-in-office"
---

# 删除背景与抠图边缘修正

选中位图，执行`图片格式 > 删除背景`。洋红色表示待删除像素。如出现选框，将它扩大到包住全部前景。

1. 选**标记要保留的区域**，在被误删的细节内部划短线。等周围区域重新计算后再补标记。

2. 在孔洞或残留背景内用**标记要删除的区域**。短线保持在边界一侧，标记用于取样，无需沿轮廓描边。

![自动识别 (洋红色)，修正标记 (+   −)，保留更改 (PNG)](./assets/remove-background.svg)

3. 单击**保留更改**，下层对象会从透明处透出。重新打开**删除背景**可修改标记，选**放弃所有更改**可还原背景。

4. 要复用抠图结果，右键选**另存为图片**并保存为 PNG。JPEG 会合并透明区域。矢量图标可直接编辑路径。
