---
name: affinity-designer-adjustment-scope
title: "矢量图层内的实时调整"
description: "把色调调整限定到一个对象及其子项，或扩大到整个图层堆栈。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["下方全部", "嵌套调整", "绘制蒙版", "调整"]
sources:
  - title: "Affinity Designer 2 · 使用调整图层"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/adjustmentLayers.html"
  - title: "Affinity Designer 2 · 应用调整"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Adjustments/adjustment_applying.html"
  - title: "Affinity Designer 2 · 图层蒙版"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/LayerMasks.html"
---

# 矢量图层内的实时调整

把色调调整限定到一个对象及其子项，或扩大到整个图层堆栈。

1. 用**图层**面板的**调整**或**图层 > 新调整**。未选中对象时，顶层调整作用于下方图层。先选择指定父对象可把调整附加在局部。

2. 将调整拖到矢量对象上可限定作用范围。只调整剪切纹理时，把调整嵌套到其像素图层。在组内改变调整顺序可控制受影响的下方同级对象。

![矢量图层内的实时调整 · 下方全部 · 嵌套调整 · 绘制蒙版](./assets/controls.svg)

3. 调整自带蒙版。选择缩略图，在像素角色中涂黑排除局部，涂白恢复。降低调整的**不透明度**可减弱整体变化。

4. 在**图层**面板双击调整修改参数。**关闭**保留实时图层，**合并**将更改并入下方图层，**删除**移除调整。
