---
name: capcut-selective-recolor
title: "蒙版跟随与 HSL 局部换色"
description: "用蒙版限定空间范围，再用 HSL 选取色相范围，保留区域外的同色部分。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [二级调色, HSL, 局部换色, 蒙版, 色相]
sources:
  - title: "How to change color of things in CapCut PC - TRICKS · CapCut PC"
    url: "https://www.youtube.com/watch?v=DW_5ktJhJCA"
  - title: "别再只会基础调色!剪映蒙版+调色组合技，让视频质感翻倍! · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=3G5VvSFuDK0"
  - title: "剪映电脑版 - 新增功能：钢笔蒙版 使用不规则形状的蒙版替换背景/调整素材中某一部分的颜色 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Y3XTNYm8STk"
---

# 蒙版跟随与 HSL 局部换色

蒙版限定上层可见范围，HSL 决定其中哪些颜色发生变化。操作前先对齐上下层的源帧和构图。

1. 按住 **Option**（Windows **Alt**）向上拖动复制并将副本静音。打开 `画面 > 蒙版`，不规则轮廓用 **钢笔** 描边，椭圆区域用 **圆形** 拉伸。

2. 副本打开 `调节 > HSL`，选目标色段，暂时把 **饱和度** 拉到底。目标外变灰说明范围过大，内部残色可能属于相邻色段。

![先用饱和度检查溢出，再局部改色](./assets/comparison.svg)

3. 还原饱和度，调整 **色相**。仍有残色时微调相邻色段。边界生硬时给蒙版略加 **羽化**。

4. 转向处给蒙版位置和大小打点。轮廓变化较大时，只选上层按 **Cmd+B**（Windows **Ctrl+B**） 分割，在后一段重新绘制路径。

![局部色相变化与周围同色区域保留效果](./assets/before-after.png)
