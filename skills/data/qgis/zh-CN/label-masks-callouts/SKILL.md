---
name: qgis-label-masks-callouts
title: "文字描边、选择性掩膜与标注牵引线"
description: "用描边、隐藏指定笔画或移动标注的方式分隔文字与底层符号。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["描边", "掩膜", "牵引线", "绘制文本描边", "启用掩膜"]
sources:
  - title: "QGIS 3.44 · 标注设置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/label_settings.html#mask-tab"
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#masks-properties"
---

# 文字描边、选择性掩膜与标注牵引线

描边沿字形外缘绘色，掩膜只阻止指定符号组件绘制，其他图层仍可见。

1. 按 **F7** 进入 **标注 → 描边**，启用 **绘制文本描边**。设置对比色、大小和不透明度。毫米单位能保持印刷描边宽度稳定。

2. 在 **掩膜** 勾选 **启用掩膜** 并设间隙。选择要隐藏的符号图层，例如只遮多层线符号的外框。

![为标注留出空间的三种方法](./assets/controls.svg)

3. 在目标层的 **图层属性 → 掩膜** 中配对 标注掩膜源与 **掩膜符号图层**。两侧都要选择，其他笔画仍从文字下方通过。

4. 移位标注可启用 **牵引线 → 绘制牵引线**。选 **简单线**，设置最短长度与端点偏移，再增大位置距离或移动标注以显示牵引线。
