---
name: affinity-designer-clip-mask
title: "图层剪切、蒙版与锁定子项"
description: "通过图层拖放位置决定哪个对象显示、哪个对象提供边界。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["拖到名称", "拖到缩略图", "锁定子项", "蒙版至下面"]
sources:
  - title: "Affinity Designer 2 · 图层拖放区"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/layerDropZones.html"
  - title: "Affinity Designer 2 · 图层剪切"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/layerClip.html"
  - title: "Affinity Designer 2 · 图层蒙版"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/LayerMasks.html"
  - title: "Affinity Designer 2 · 移动工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_move.html"
---

# 图层剪切、蒙版与锁定子项

通过图层拖放位置决定哪个对象显示、哪个对象提供边界。

1. 在**窗口 > 图层**中把图稿行拖到形状的**名称**上。图稿成为缩进的子项，受父级轮廓剪切。父级仍可显示自身填充与笔画。

2. 制作蒙版时交换角色，把已填充形状拖到图稿的**缩略图**上。若图稿就在其下，右键单击形状，选**蒙版至下面**。形状改为控制可见性。

![图层剪切、蒙版与锁定子项 · 拖到名称 · 拖到缩略图 · 锁定子项](./assets/controls.svg)

3. 用**移动工具 (V)** 选中剪切父级，启用**锁定子项**可在内容不动的情况下调整边界。调整时按住**空格键**临时切换当前设置。

4. 选中剪切子项，执行**图层 > 排列 > 移到外部**解除剪切。对蒙版按 **Shift** 单击折叠状态的缩略图可停用或恢复，红斜线表示已停用。
