---
name: photoshop-teal-orange-grading
title: "Camera Raw 青橙电影调色"
description: "用三个色轮分开青色暗部与暖色肤色，再用平衡控制冷暖交界。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [青橙色, 电影感, Camera Raw, 颜色分级, 人像调色]
sources:
  - title: "新增和增强功能 | Adobe Camera Raw 2020 年 10 月版"
    url: "https://helpx.adobe.com/cn/camera-raw/using/whats-new/2021.html"
  - title: "Split Toning Effect in Photoshop Tutorial - Shutter...Evolve"
    url: "https://www.shutterevolve.com/split-toning-effect-in-photoshop/"
  - title: "电影色调，调电影常见的青黄色调教程 - 人物调色 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2016/143003.html"
  - title: "在 Photoshop 中访问“发现”面板"
    url: "https://helpx.adobe.com/cn/photoshop/using/photoshop-discover.html"
---

# Camera Raw 青橙电影调色

适合主体受暖光照射、背景偏暗的画面。色轮按明暗范围染色，同等亮度的皮肤和背景会一起变色。

1. 选 `图层 > 智能对象 > 转换为智能对象`，再按 **Shift+Cmd+A**（Windows **Shift+Ctrl+A**）打开 `滤镜 > Camera Raw 滤镜`。也可按 **Cmd+F**（Windows **Ctrl+F**）在“发现”中搜索 `Camera Raw 滤镜`。
2. 展开 **编辑 > 颜色分级**，分别切换到单个色轮，按 **色相 / 饱和度** 输入 **阴影 195° / 24**、**中间调 32° / 6**、**高光 38° / 18**。明亮度保持 0。色点离圆心越远，饱和度越高。

![阴影偏青，中间调和高光偏暖的三个色轮](./assets/wheels.svg)

3. 先设 **混合 50、平衡 +10**。过渡生硬时把混合推向 70。下颌染青时把平衡推向 +25，让暖色覆盖更多中间调。
4. 如果只有一侧脸颊偏青，点 **确定**，选中 **智能滤镜** 的白色蒙版，用黑色 **画笔（B）** 以 15–25% **不透明度** 轻刷该处。同一蒙版下的其他滤镜也会减弱。

![混合调节重叠范围，平衡为正时高光影响更大](./assets/balance.svg)

![黄昏场景插画的青橙调色前后对比](./assets/before-after.png)
