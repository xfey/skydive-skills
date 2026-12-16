---
name: rhino-viewport-navigation
title: "工作视窗目标点、旋转与已命名视图"
description: "调整视图旋转中心，用已命名视图恢复摄影机位置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["RotateView", "Pan", "Zoom", "NamedView", "NamedCPlane", "平移", "旋转"]
sources:
  - title: "McNeel · Rhino 8 · RotateView"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/rotateview.htm"
  - title: "McNeel · Rhino 8 · Pan"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/pan.htm"
  - title: "McNeel · Rhino 8 · Zoom"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zoom.htm"
  - title: "McNeel · Rhino 8 · NamedView"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedview.htm"
  - title: "McNeel · Rhino 8 · NamedCPlane"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedcplane.htm"
---

# 工作视窗目标点、旋转与已命名视图

摄影机朝向目标点。平移时两者一起移动，旋转时摄影机绕中心移动。

- 在透视图按住鼠标右键拖动可旋转视图 `_RotateView`。在平行视图中同样操作会平移，按住 ⌘（Windows 用 Ctrl）拖动可强制旋转。

- 透视图中用 **Shift + 右键拖动**平移 `_Pan`。将光标放在物件上，用 ⇧⌘ + 右键拖动（Windows 用 Ctrl+Shift + 右键拖动）绕物件旋转。

![工作视窗目标点、旋转与已命名视图 · 平移 / 旋转](./assets/controls.svg)

- 滚轮缩放。选取物件后输入 `_Zoom _Selected`，以选取范围为中心。`_Zoom _Extents` 显示全部可见物件。

- 在**已命名视图** `_NamedView` 中用**另存为**记录视角，**还原**到当前或浮动工作视窗。用**已命名工作平面** `_NamedCPlane` 单独保存工作格线。
