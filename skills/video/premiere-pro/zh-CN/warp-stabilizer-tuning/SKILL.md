---
name: premiere-pro-warp-stabilizer-tuning
title: "用变形稳定器稳住跟拍并保留建筑直线"
description: "对比稳定方法，观察边界位移，平衡平滑度、裁切量和透视变形。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["变形稳定器", "手持", "子空间变形", "自动缩放"]
sources:
  - title: "在 Premiere 中使用变形稳定器稳定抖动素材 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/stabilize-shaky-footage-using-warp-stabilizer.html"
  - title: "在 Premiere 中调整变形稳定器设置 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/warp-stabilizer-settings.html"
  - title: "在 Premiere 中管理嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
---

# 用变形稳定器稳住跟拍并保留建筑直线

跟拍要保留前进运动。看门框判断扭曲，看自动缩放数值判断损失了多少构图。

1. 先修到一段连续运动。素材尺寸和序列不符时，右键**嵌套**，在外层稳定。按 **Shift+7**，把**视频效果 > 扭曲 > 变形稳定器**拖到镜头上。
2. 分析完成后按 **Shift+5** 打开**效果控件**。设**结果 > 平滑运动**，**平滑度**从 **5–10%** 起。接近固定机位时才试**无运动**。

![选择运动模型](./assets/methods.svg)

3. 若**子空间变形**让竖线起伏，把**方法**改为**位置、缩放、旋转**，纯平移可再试**位置**。对比迈步时门框是否笔直。
4. 选**取景 > 仅稳定**查看游动黑边。改回**稳定、裁剪、自动缩放**，查看缩放量。若升到 120%，视野损失已很明显。
5. 降低平滑度，或把**高级 > 更少裁剪 ↔ 更多平滑**移向少裁剪。若延长了源范围，重新点**分析**纳入新增帧。

![缩放越大，保留视野越小](./assets/crop.svg)
