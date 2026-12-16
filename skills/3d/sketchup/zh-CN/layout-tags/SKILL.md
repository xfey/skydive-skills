---
name: sketchup-layout-tags
title: "LayOut 视口标记与线型替代"
description: "让同一模型的多个视口分别使用不同显隐组合与出图线型。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "标记替代", "虚线比例", "线条比例"]
sources:
  - title: "LayOut · Managing Changes and Updates to SketchUp Files"
    url: "https://help.sketchup.com/zh-cn/layout/managing-model-references"
  - title: "LayOut · Working with Dashes in SketchUp Files"
    url: "https://help.sketchup.com/zh-cn/layout/styling-sketchup-linework"
  - title: "LayOut · Using Layers"
    url: "https://help.sketchup.com/zh-cn/layout/using-layers"
---

# LayOut 视口标记与线型替代

选中一个视口 → **SketchUp 模型 → 标记**。展开文件夹，单击标记或文件夹旁的眼睛。局部替代不影响其他视口或源 SKP。

- 按 **⌘**（Windows **Ctrl**）选不连续行，按 **Shift** 连选。关闭的文件夹仍会遮住已打开的子标记。对象缺失时还应查看 SketchUp 中的父项。

- 选择**矢量**或**混合**获得清晰线条。单击**线型**列的**默认**或线型预览，指定该标记的虚线样式、颜色和边线宽度。

![场景  ·  默认线型 · 视口  ·  局部替代](./assets/controls.svg)

- 视口**线条比例**设 `1.0` 可按指定线宽输出，设 `2` 会让实际线宽加倍。**虚线比例**单独控制图案间距。

- 用标记重置控件恢复场景可见性。线型恢复**默认**即可继承视口设置。刷新模型后局部替代可能仍然生效。

- **LayOut 图层**管理页面上的视口与标注。隐藏图纸图层会隐藏整个视口。标记控制视口内部的模型对象。
