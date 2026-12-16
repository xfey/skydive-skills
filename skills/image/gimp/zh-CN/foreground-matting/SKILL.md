---
name: gimp-foreground-matting
title: "前景选择与抠图边缘细化"
description: "用前景和背景笔触标记不确定的边缘像素。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["前景选择", "Matting Levin", "Matting Global", "预览蒙版", "选区路径"]
sources:
  - title: "GIMP 3.0 — 前景选择"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-foreground-select.html"
  - title: "GIMP 3.0 — Using Quick Mask Mode"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-quickmask.html"
---

# 前景选择与抠图边缘细化

外轮廓圈定搜索区域，内部笔触提供估算蒙版所用的颜色样本。

`工具 > 选择工具 > 前景选择`

1. 宽松圈住前景，留一窄圈背景。按 **Enter** 进入标记状态。
2. 画过有代表性的前景颜色和纹理，笔刷要留在确定属于前景的范围内。
3. 误入背景的地方用**绘制背景**。把模糊交界标回未知，交给算法重算。

![搜索范围 · 取色笔触 · 前景蒙版](./assets/diagram.svg)

4. 切换**预览蒙版**，用小笔刷细修。Matting Levin 占用内存过大时可试 Matting Global。
5. 点**选择**确认。用选区初始化图层蒙版，保留边缘的半选状态。
