---
name: obs-studio-scroll-viewport
title: "滚动速度与可视范围"
description: "按源尺寸和速度计算重复周期，限定滚动画面的可见区域。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["滚动", "水平速度", "循环"]
sources:
  - title: "Scroll Filter"
    url: "https://obsproject.com/zh-cn/kb/scroll-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 滚动速度与可视范围

滚动滤镜让纹理经过可视窗口。纹理决定重复单元，窗口决定一次能看见多少。

1. 右击源打开`滤镜`，在`效果滤镜`添加`滚动`。若重复内容间需要空隙，可给输入图像留透明边距。

2. `水平速度`和`垂直速度`可设为每秒 −500 至 500 像素。0 停止该轴，改变正负号可反向。

3. 启用`限制宽度`或`限制高度`限定可视区域。宽度设为 300 时，一次能看到 1200 像素长条的四分之一。

![300 像素的可视窗口显示 1200 像素长条的四分之一](./assets/diagram.svg)

4. 开启`循环`后，单轴滚动的**周期 = 输入长度 / 速度绝对值**。1200 像素长条以 100 px/s 滚动，每 12 秒重复一次。

5. 先缩放再滚动会改变输入长度和周期。事后缩放场景项则同时改变画面尺寸和视觉速度，周期保持不变。
