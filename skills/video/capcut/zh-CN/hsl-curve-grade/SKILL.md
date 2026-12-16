---
name: capcut-hsl-curve-grade
title: "用 HSL 和曲线调出青蓝背景与暖肤色"
description: "把蓝色往青色偏移，单独提亮橙色，再用三点曲线拉开明暗。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [电影感调色, HSL, 曲线, 青橙色, 肤色]
sources:
  - title: "剪映创作课堂"
    url: "https://www.capcut.cn/learning"
  - title: "1分钟学会HSL调色案例 · 电脑版剪映剪辑入门技巧 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV17DK26jExW/"
  - title: "Master Capcut Color Grading in 30 Minutes · Content Creators"
    url: "https://www.youtube.com/watch?v=6ZQLtduEbZ4"
  - title: "Master Color Grading in CapCut: Achieve Cinematic Quality Easily"
    url: "https://www.capcut.com/resource/capcut-color-grading"
---

# 用 HSL 和曲线调出青蓝背景与暖肤色

适合蓝天或水面前的日光人像。HSL 会影响画面里所有同色区域，蓝色衣服也会跟着变。

1. 选中素材，打开 `调节 > 基础`。参考与脸部受光一致的灰白物体校正 **色温、色调**。云层过亮时回收 **高光**。
2. 切到 `调节 > HSL`，选蓝色，先试 **色相 −20** 往青色偏、**饱和度 −10、亮度 −8**。再选橙色，按同样顺序调到 **0 / −5 / +5**，稍微提亮脸部。

![蓝色和橙色分别调节色相、饱和度与亮度](./assets/hsl.svg)

3. 打开 `调节 > 曲线`，在白色亮度曲线正中加点稳住中间调。左下四分之一处略压低，右上四分之一处略抬高，黑白端点不动。
4. 按网格比例估算输入与输出，参考 **25 → 21、50 → 50、75 → 79**。头发暗部糊成一片时，把左下控制点往对角线收回。

![锁定中间调的浅 S 形亮度曲线](./assets/curve.svg)

![水面偏青、肤色保暖的调色前后示意](./assets/before-after.png)
