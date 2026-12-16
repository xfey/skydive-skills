---
name: photoshop-color-range-cutout
title: "色彩范围的取样、颜色容差与本地化颜色簇"
description: "分别控制颜色相似度和空间范围，将灰度预览转为保留半透明边缘的蒙版。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [色彩范围, 颜色容差, 网眼, 产品抠图, 溢色]
sources:
  - title: "在 Photoshop 中选择颜色范围 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/make-selections/freehand-selections/select-a-color-range-in-photoshop.html"
  - title: "在 Photoshop 中添加和编辑图层蒙版 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "工具抠图，色彩范围命令原理使用教程 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2020/148812.html"
  - title: "快速抠图，色彩范围抠图教程 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2015/137294.html"
---

# 色彩范围的取样、颜色容差与本地化颜色簇

**颜色容差** 控制与样本颜色的相似程度，**范围** 限定选区从取样点向外延伸的距离。

1. 选 `选择 > 色彩范围`，也可按 **Cmd+F**（Windows **Ctrl+F**）在“发现”中搜索 `色彩范围`。选 **取样颜色**，单击有代表性的像素。
2. 预览选 **选区**。按住 **Shift** 单击添加样本，按住 **Option**（Windows **Alt**）单击减去样本。白色选中，黑色排除，灰色部分选中。
3. 增加 **颜色容差** 可纳入更多相近色。启用 **本地化颜色簇** 并降低 **范围**，排除远处同色区域。全图选同色时关闭此项。

![背景选区，蓝色背景，取样颜色，反相蒙版](./assets/diagram.svg)

4. 若取样的是要隐藏的部分，勾选 **反相**。点 **确定**，再点 **添加图层蒙版**。保留选区新建调整图层也会自动生成蒙版。
5. 按住 **Option**（Windows **Alt**）单击蒙版缩略图检查覆盖。实心区域可刷成黑白，细边保留灰阶过渡。

![反相前的预览，背景，细边，产品实体](./assets/settings.svg)
