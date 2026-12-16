---
name: cinema-4d-effector-follow-separate
title: "继承、推离与目标对齐"
description: "传递动作，分开过密的中心点，再按最终位置计算朝向。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动图形", "效果器", "继承", "推离", "目标"]
sources:
  - title: "Cinema 4D 2026 · Inheritance · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEINHERITANCE-MGINHERITANCEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Target · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OETARGET-MGTARGETEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Push Apart · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPUSHAPART-MGPUSHAPARTEFFECTOR_GROUPEFFECTOR.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 继承、推离与目标对齐

传递动作，分开过密的中心点，再按最终位置计算朝向。

- 添加**运动图形 → 效果器 → 继承**并链接对象。**直接**读取参考变换，**动画**使用源动作。用步幅间隙错开各克隆的开始时间。

- 要过渡到另一组运动图形分布，用**变体运动对象**。对应关系取决于索引，应匹配数量和排列顺序。

![继承 (步幅间隙) → 推离 (半径 × 2) → 目标 (局部 Z)](./assets/controls.svg)

- 把**推离**放在位置变化之后。单位缩放下半径 10 cm 对应两中心间距 20 cm。密集处提高迭代，或用分散缩放缩小重叠副本。

- 最后加**目标**并链接目标对象。克隆局部 Z 轴朝向目标。面向视图时用摄像机目标，后续再改位置可能使朝向偏离。
