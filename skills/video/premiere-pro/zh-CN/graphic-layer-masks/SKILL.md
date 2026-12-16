---
name: premiere-pro-graphic-layer-masks
title: "图形图层遮罩：文本、形状、填充与反转"
description: "用可编辑文本或形状作为遮罩，限制同一图形内下方图层的显示范围。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["文本遮罩", "形状遮罩", "属性", "剪辑图层"]
sources:
  - title: "在 Premiere 中使用文字或形状进行遮罩"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/mask-with-text-or-shape-using-properties-panel.html"
  - title: "在 Premiere 中创建剪辑图层"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/create-a-clip-layer.html"
  - title: "在 Premiere 中对文本和图形图层进行分组"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/group-text-and-graphic-layers.html"
---

# 图形图层遮罩：文本、形状、填充与反转

遮罩作用于图形内部的图层堆栈，通过分组可限定受影响的下层。

1. 按 **T** 创建文字或绘制形状。选中图形，在**窗口 > 属性 > 新建图层 > 从文件创建**添加图像或视频作为剪辑图层。

2. 将文字或形状排在内容上方。按住 **Shift** 多选相关图层，点**创建组**，使其他图层不受遮罩影响。

3. 选上层，启用**外观 > 文本遮罩**或**形状遮罩**。其轮廓显示组内下方内容。

![图形内部的形状遮罩范围](./assets/controls.svg)

4. 启用**仅遮罩填充**可排除描边和阴影。**反转**保留轮廓外部，挖空内部。

5. 移动遮罩层改变窗口位置，移动剪辑层改变窗口内取景。按 **Shift+5** 在**效果控件**调整**矢量运动**可变换整个图形。
