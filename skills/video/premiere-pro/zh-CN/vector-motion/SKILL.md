---
name: premiere-pro-vector-motion
title: "矢量运动：图层变换、锚点与缩放"
description: "分别调整图形内部图层，或在栅格化前对整个矢量图形设置动画。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["矢量运动", "锚点", "图形", "缩放"]
sources:
  - title: "在 Premiere 中使用矢量运动编辑矢量图形"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/edit-vector-graphics-using-vector-motion-effect.html"
  - title: "在 Premiere 中向剪辑应用“运动”效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/apply-motion-effect.html"
---

# 矢量运动：图层变换、锚点与缩放

图层变换调整内部布局。矢量运动作用于整个图形，让文字和形状保留矢量细节。

1. 选中图形，在**窗口 > 属性**中点选单个图层。修改其位置或缩放，改变与其他图层的相对关系。

2. 按 **Shift+5** 展开**效果控件 > 矢量运动**，点效果标题，在**节目监视器**显示变换手柄。

3. 先用**锚点**指定变换中心，再用**位置**指定该中心在序列中的坐标。只改锚点可能使画面移位。

![变换范围与锚点](./assets/controls.svg)

4. 围绕锚点调**缩放**与**旋转**。放大文字和形状时优先用**矢量运动**。普通**运动**缩放已栅格化的合成结果，包括位图层。

5. 点属性旁的**切换动画**，移动播放头并改值。图形中的位图仍受自身分辨率限制。
