---
name: davinci-resolve-hsl-curves
title: "色相对色相、饱和度、亮度与亮度对饱和度曲线"
description: "用三个取样点限定范围，按输入颜色偏移色相、改变饱和度或调整亮度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["曲线", "色相对色相", "色相对饱和度", "色相对亮度", "亮度对饱和度"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3121–3127"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3121"
---

# 色相对色相、饱和度、亮度与亮度对饱和度曲线

第一个属性决定横轴的输入范围，纵向位移调整第二个属性。水平中线表示不作调整。

1. 按 **Shift+6** 到调色页，打开 `曲线 > 色相对色相`，在检视器取样生成三点。上下拖中点偏移色相，向外拉开两侧锚点拓宽过渡。

2. 在 `色相对饱和度` 中上拉增饱和，下拉减饱和。`色相对亮度` 调节该色区明暗。色相轴两端的红色首尾相接。

3. 在 `亮度对饱和度` 中从左到右由暗至亮。固定中间调，下拉左端可去除暗部杂色，下拉右端可降低高光饱和度。

![按色相局部增饱和与按亮度降低暗部饱和度](./assets/diagram.svg)

4. 用 `饱和度对饱和度` 按原饱和度选区。只下拉右侧可压低浓烈颜色，保持中性色。右键点击控制点将其移除。

5. 同一节点内的色相曲线均对节点输入 RGB 取样。若要按偏移后的色相取样，按 **Option+S**（Windows **Alt+S**）添加下游串行节点。
