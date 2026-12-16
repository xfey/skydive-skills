---
name: libreoffice-draw-layers
title: "图层的可见性与打印控制"
description: "分别控制对象编辑、显示与打印，区分图层和叠放顺序。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "图层", "锁定", "可打印"]
sources:
  - title: "About Layers"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/layers.html"
  - title: "Moving Objects to a Different Layer"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/layer_move.html"
  - title: "Working With Layers"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/layer_tipps.html"
---

# 图层的可见性与打印控制

在 Draw 选择`插入 > 层`。底部标签决定新对象所在的图层。

1. 命名后分别设置**可见**、**可打印**和**锁定**。辅助图层可以保持可见但不打印。

2. 按住对象直到边缘闪动，拖到目标层标签上即可改变所属层。

![可见 · 可打印 · 锁定](./assets/draw-layers.svg)

3. 用`格式 > 层`修改当前图层。要选择其中的对象需先解除锁定。

4. 普通对象的叠放次序不由图层标签决定。用`形状 > 排序`调整前后顺序。控件层始终位于前方。
