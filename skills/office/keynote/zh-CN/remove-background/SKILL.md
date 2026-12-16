---
name: keynote-remove-background
title: "移除背景与即时 Alpha 颜色选取"
description: "按相近颜色清除连续区域或分散色块，再局部恢复边缘。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["移除背景", "即时 Alpha", "还原"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中编辑图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan811faceea/mac"
---

# 移除背景与即时 Alpha 颜色选取

按相近颜色清除连续区域或分散色块，再局部恢复边缘。

1. 要按**即时 Alpha** 的方式去色，选中照片，打开`格式 > 图像 > 移除背景`。Keynote 讲演会先尝试自动抠图。

2. 在残余背景色上缓慢拖移，随着拖移距离增大，选区逐渐扩展到邻近的相似颜色。

3. 在细小边缘附近短距离拖移。按住 ⌥ 拖移可移除整张图像中该颜色的所有区域，包括不相连的色块。

![拖移（相邻颜色），⌥ + 拖移（全部匹配区域），⇧ + 拖移（恢复颜色）](./assets/diagram.svg)

4. 主体被误删时，按住 ⇧ 在透明区域拖移，将局部颜色加回图像。

5. 在去色控制中点按**还原**可重新开始。点按**完成**使选定区域透明。
