---
name: capcut-hsl-curve-grade
title: "HSL 分色调节与亮度曲线"
description: "按颜色范围分别调节色相、饱和度、亮度，再用三点亮度曲线控制反差。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [调色, HSL, 曲线, 亮度, 对比度]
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

# HSL 分色调节与亮度曲线

HSL 作用于所选色相范围内的全部像素，亮度曲线按输入亮度重新分配明暗。先校正原片再叠加两种调整。

1. 在 `调节 > 基础` 参考中性区域校正 **色温、色调**。亮部仍有细节时下调 **高光** 恢复层次。
2. 打开 `调节 > HSL` 选色块。**色相** 控制偏色方向，**饱和度** 控制鲜艳程度，**亮度** 控制明暗。按此顺序可试蓝色 **−20 / −10 / −8**、橙色 **0 / −5 / +5**。

![蓝色和橙色分别调节色相、饱和度与亮度](./assets/hsl.svg)

3. 打开 `调节 > 曲线`，在白色亮度曲线正中加点稳住中间调。左下四分之一处略压低，右上四分之一处略抬高，黑白端点不动。
4. 曲线横轴为输入、纵轴为输出。按网格百分比试 **25 → 21、50 → 50、75 → 79**。将两侧控制点移回对角线，可减弱对应区间的调整。

![锁定中间调的浅 S 形亮度曲线](./assets/curve.svg)

![蓝色范围偏色与暖色范围独立调整示意](./assets/before-after.png)
