---
name: premiere-pro-responsive-lower-third
title: "响应式设计：图层固定与开场、结尾动画保护"
description: "将图层边缘固定到文字或视频帧，改变图形时长时保留首尾动画节奏。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["响应式设计", "固定到", "保护区间", "动态图形模板", "基本图形"]
sources:
  - title: "在 Premiere 中创建响应式图形 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/create-responsive-graphics.html"
  - title: "在 Premiere 中保留片头和片尾动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/preserve-intro-outro-animations-while-creating-responsive-design-graphics.html"
  - title: "在 Premiere 中使用属性面板为图层添加动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
  - title: "在 Premiere 中将图形导出为动态图形模板 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/export-graphic-as-a-motion-graphics-template.html"
---

# 响应式设计：图层固定与开场、结尾动画保护

位置约束响应布局变化，时间保护区决定修剪时哪一段可伸缩。

1. 按 **T** 创建文本，在同一图形内添加形状。在**窗口 > 属性**调整层序，改变形状尺寸设定文字周围的初始内边距。

2. 选形状，打开**响应式设计 - 位置 > 固定到**，选文本层或视频帧。固定单边可跟随该侧。固定相对两边可在目标缩放时保持两侧边距。

![固定四边保持内边距](./assets/before-after.png)

3. 选中图形，按 **Shift+5** 在**效果控件 > 矢量运动 > 位置**设置动画，确定从首尾算起覆盖动画的区间。

4. 在**属性**设置**开场持续时间**和**结尾持续时间**覆盖相应区间。拖动图形边缘时，可伸缩的中段时长等于总时长减去两段保护时长。

5. 只选这一个 Premiere 原生图形，右键选**导出为动态图形模板**，保存 .mogrt。导入的 After Effects 模板无法用此命令重新导出。

![仅中段随时长拉伸](./assets/protected.svg)
