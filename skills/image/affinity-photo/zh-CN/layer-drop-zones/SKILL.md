---
name: affinity-photo-layer-drop-zones
title: "图层面板中的剪切与蒙版拖放区"
description: "按拖放位置区分受父项剪切的子图层、控制父项的蒙版和普通排序。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["剪切", "蒙版", "图层", "缩略图", "名称", "行间"]
sources:
  - title: "Affinity Photo 2 · 图层拖放区"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerDropZones.html"
  - title: "Affinity Photo 2 · 图层剪切"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LayerOperations/clipping.html"
  - title: "Affinity Photo 2 · 图层蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/LayerMasks.html"
---

# 图层面板中的剪切与蒙版拖放区

按拖放位置区分受父项剪切的子图层、控制父项的蒙版和普通排序。

1. 在 **图层** 面板中，拖到目标 **缩略图** 上，观察蓝色短竖条或缩略图边框。松开后，拖入的图层作为蒙版控制目标的可见性。

2. 拖到目标 **名称** 上执行剪切，观察横向高亮条或整行边框。缩进的子图层保留自身颜色，只在父项的可见轮廓内显示。

![图层面板中的剪切与蒙版拖放区 · 缩略图 · 名称 · 行间](./assets/controls.svg)

3. 两行之间的通栏横线只改变堆叠顺序。展开父项查看嵌套。将子项拖到父项栏上方或下方可回到父项所在层级。

4. 用 **排列 > 移到内部** 剪切到上方对象，或用 **移到外部** 解除。使用移动工具时，**锁定子项** 可在缩放父项时保持子项大小。按住空格键可临时反转此设置。
