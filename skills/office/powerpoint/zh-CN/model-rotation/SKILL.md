---
name: powerpoint-model-rotation
title: "三维模型视图、转盘与平滑切换"
description: "区分模型空间旋转与外框缩放，用平滑切换衔接两个模型视图。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [三维模型, 转盘, 平移和缩放, 平滑]
sources:
  - title: "利用三维模型获得创意 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/get-creative-with-3d-models"
  - title: "PowerPoint 中的 3D 动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/3d-animation-effects-in-powerpoint"
  - title: "平滑切换：提示和技巧 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/morph-transition-tips-and-tricks"
---

# 三维模型视图、转盘与平滑切换

用`插入 > 三维模型`选择本地模型。拖动中央三维控件旋转模型，普通旋转柄则让外框在页面平面内旋转。

1. 从**三维模型视图**选择预设。启用**平移和缩放**后，在框内拖动可调整取景，缩放控件改变放大倍率。

2. Windows 选`动画 > 转盘`，在**效果选项**中按可用设置选择轴和方向。同一角度下，增大**持续时间**会减慢旋转。

![模型视图 (0°)，转盘 (45°)，平滑 (90°)](./assets/model-rotation.svg)

3. 要指定结束姿态，按 ⌘⇧D（Windows 为 Ctrl+Shift+D）复制页面，在副本上旋转同一模型，再对副本应用`切换 > 平滑`。

4. 缺少 Windows 三维动画库的 Mac 版本可用双页法。相同首尾姿态无法表示完整一圈，可插入中间姿态。
