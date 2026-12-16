---
name: rhino-trimmed-surfaces
title: "修剪边界、底层曲面与合并"
description: "区分删除可见区域、缩小底层曲面与合并曲面。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Trim", "Split", "Untrim", "ShrinkTrimmedSrf", "MergeSrf", "修剪", "取消修剪"]
sources:
  - title: "McNeel · Rhino 8 · Trim"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/trim.htm"
  - title: "McNeel · Rhino 8 · Split"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/split.htm"
  - title: "McNeel · Rhino 8 · ShrinkTrimmedSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/shrinktrimmedsrf.htm"
  - title: "McNeel · Rhino 8 · MergeSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/mergesrf.htm"
---

# 修剪边界、底层曲面与合并

已修剪的面仍有矩形参数域，修剪环决定其中哪部分可见。

- **修剪** `_Trim`（⌘+T，Windows 用 Ctrl+T）先选切割物件，再点要删的部分。**分割** `_Split` 先选被分割物件，再选切割物件，保留所有部分。

- **曲面 → 曲面编辑工具 → 取消修剪** `_Untrim` 移除指定修剪边界。启用**保留修剪物件**可重复使用轮廓。

![修剪边界、底层曲面与合并 · 修剪 / 取消修剪 / 缩回已修剪曲面](./assets/controls.svg)

- **缩回已修剪曲面** `_ShrinkTrimmedSrf` 将底层曲面收至修剪区域附近。之后取消修剪也只能恢复缩小后的曲面。

- **合并** `_MergeSrf` 要求公共边完整且未修剪。**平滑**与**圆度**控制旧接缝处的过渡。需要保留可选边时使用组合。
