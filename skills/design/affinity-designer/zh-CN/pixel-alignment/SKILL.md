---
name: affinity-designer-pixel-alignment
title: "像素对齐与按整体像素移动"
description: "在移至整数坐标和保留原有像素小数偏移之间切换。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["起点", "强制像素对齐", "按整体像素移动", "吸附"]
sources:
  - title: "Affinity Designer 2 · 强制像素对齐"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/DesignAids/pixelAlign.html"
  - title: "Affinity Designer 2 · 吸附"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/DesignAids/snapping.html"
  - title: "Affinity Designer 2 · 查看"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/GetStarted/view.html"
---

# 像素对齐与按整体像素移动

在移至整数坐标和保留原有像素小数偏移之间切换。

1. 启用工具栏的**强制像素对齐**，关闭**按整体像素移动**。移动对象、节点或手柄时即可将它们对齐到整像素网格。

2. 若一条边位于 **X = 2.25 px**，拖到 5 px 附近可落在 **5.00 px**。小数边界重新对齐时尺寸也可能略有变化。

![像素对齐与按整体像素移动 · 起点 · 强制像素对齐 · 按整体像素移动](./assets/controls.svg)

3. 保持对齐开启，再启用**按整体像素移动**，此时位移取整数。移动 **+3 px** 后落在 **5.25 px**，原有小数部分保留。

4. 在**吸附**中关掉偏离整像素的参考线或对象目标，以免覆盖像素对齐。启用像素对齐时**吸附到网格**不可用。切换到**视图 > 视图模式 > 像素**并放大观察边缘。
