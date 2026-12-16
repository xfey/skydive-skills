---
name: premiere-pro-nested-picture-in-picture
title: "嵌套序列：源序列联动与实例运动"
description: "将多层剪辑整体变换，区分源序列共享编辑与外层实例动画。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["嵌套", "画中画", "运动", "序列复用"]
sources:
  - title: "在 Premiere 中管理嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
  - title: "在 Premiere 中嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/nest-a-sequence-in-another-sequence.html"
  - title: "在 Premiere 中使用属性面板为图层添加动画 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
---

# 嵌套序列：源序列联动与实例运动

嵌套将时间轴选区替换为一个序列剪辑，内部图层仍可编辑。

1. 选中需组合的剪辑，右键选**嵌套**并命名。需独立混音的音频或背景层留在选区外。

2. 选嵌套剪辑按 **Shift+5**，展开**效果控件 > 运动**。**缩放**改变合成尺寸，**位置**用父序列像素坐标指定锚点位置。

![内部图层与独立背景](./assets/nest.svg)

3. 启用属性秒表，在另一帧更改数值。外层动画带动所有内部图层，保持它们的相对位置。

4. 开启嵌套插入模式后，从**项目**再次拖入源序列。各实例有独立的外层效果。双击嵌套可编辑共用内容。

5. 源序列加长后，拉长外层出点才能显示新增帧。若要独立编辑内部内容，先在**项目**复制序列再插入。

![整体缩放嵌套画面](./assets/before-after.png)
