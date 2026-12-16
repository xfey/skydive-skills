---
name: qgis-label-positioning
title: "用附加存储移动、旋转和固定标注"
description: "按要素存储手动位置，解除固定并清除单项重设。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["移动标注", "旋转标注", "固定标注", "附加存储"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#the-label-toolbar"
  - title: "QGIS 3.44 · 标注设置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/label_settings.html#placement-tab"
---

# 用附加存储移动、旋转和固定标注

标注工具栏可按要素键保存坐标和角度，几何位置保持原样。

1. 按 **F7** 打开 **标注** 并启用。标注工具栏选 **移动标注、图表或牵引线**。若提示创建附加存储，选稳定唯一键，让保存的位置能关联回正确记录。

2. 单击标注，再点击目标位置。用移动工具重新选中并按 **Delete** 可清除存储的位置，交回自动排布。

![逐要素标注重设](./assets/controls.svg)

3. 用 **旋转标注** 单击拾取标注，再单击确定角度。此工具下按 **Delete** 可单独清除存储的旋转角度。

4. 用 **固定/取消固定标注和图表位置** 单击或框选可固定。按住 **Shift** 解除，按住 **⌘**（**Ctrl**）切换。关联字段可在 **图层属性 → 附加存储** 查看。
