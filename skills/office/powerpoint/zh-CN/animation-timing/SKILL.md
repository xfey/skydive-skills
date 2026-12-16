---
name: powerpoint-animation-timing
title: "动画窗格中的顺序、延迟与持续时间"
description: "给同一对象叠加效果，根据前一项的起止时间计算播放时刻。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [动画窗格, 与上一动画同时, 上一动画之后, 延迟, 持续时间]
sources:
  - title: "对一个对象应用多个动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/apply-multiple-animation-effects-to-one-object"
  - title: "将文本和对象制作成动画 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/training/animate-text-or-objects"
---

# 动画窗格中的顺序、延迟与持续时间

打开`动画 > 动画窗格`并添加效果。Mac 再次选中对象，从效果库选另一项。Windows 用**添加动画**追加，避免替换原效果。

1. 上下拖动行调整顺序。Mac 选效果并展开**计时**（Windows 从行菜单选**计时**）。**单击时**开始新的一组播放。

2. **与上一动画同时**从前一项开始时计算**延迟**，**上一动画之后**从其结束时计算。**持续时间**单独控制播放长度。

![单击时、与上一动画同时、上一动画之后](./assets/animation-timing.svg)

3. A 持续 2 秒，B 与 A 同时开始但延迟 0.5 秒、持续 1.5 秒，两者均在第 2 秒结束。C 在 B 之后延迟 0.5 秒，从第 2.5 秒开始。

4. Windows 窗格若有**显示高级日程表**，移动色条可改起点，拖尾端可改时长。Mac 在**计时**中输入数值。
