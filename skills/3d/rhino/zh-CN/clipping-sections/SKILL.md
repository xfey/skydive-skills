---
name: rhino-clipping-sections
title: "截平面厚度、剖面类型与图纸"
description: "按视图和物件限制截断范围，指定剖面样式并生成图纸。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ClippingPlane", "ClippingSections", "Layer", "ClippingDrawings", "UpdateClippingDrawings", "剖面类型", "自定义厚度"]
sources:
  - title: "McNeel · Rhino 8 · clippingplane"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/clippingplane.htm"
  - title: "McNeel · Rhino 8 · 剖面类型"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/popup_moreinformation/sectionstyle.htm"
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/layer.htm"
---

# 截平面厚度、剖面类型与图纸

**查看 → 截平面** `_ClippingPlane` 放置截断控件。三角形指向可见侧，缩放控件可改变其显示范围。

- 在属性的**截断的视图**与**被截断的物件**中选择视图、包含或排除的图层和物件。**反转方向**切换可见侧，**自定义厚度**限制可见深度。

- Rhino 8 用**出图 → 剖面 → 创建** `_ClippingSections`。选取物件或按 Enter 使用全部。指定方向，连续放置截面，设置**名称**并**保存到已命名视图**以便调用。

![截平面厚度、剖面类型与图纸 · 反转方向 / 自定义厚度 / 剖面类型](./assets/controls.svg)

- 被截物件设**断面类型 → 以截平面**，截平面再选**以图层** `_Layer` 或**自定义**。剖面类型中的图案、旋转和缩放与边界颜色、线型和线宽比例分别设置。

- **创建图纸** `_ClippingDrawings` 在世界顶视平面放置剖面及可选背景。移动截平面会刷新动态图纸，修改源几何后用**更新图纸** `_UpdateClippingDrawings`。
