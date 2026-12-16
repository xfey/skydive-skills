---
name: affinity-photo-blend-ranges
title: "混合范围与边缘覆盖"
description: "根据源图层或下方合成结果的明暗控制可见性，用覆盖贴图单独调整消除锯齿效果。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["混合范围", "混合选项", "源图层范围", "基本成分范围", "覆盖贴图"]
sources:
  - title: "Affinity Photo 2 · 图层混合范围"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Photo 2 · 图层面板（Photo 角色）"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/layersPanel.html"
---

# 混合范围与边缘覆盖

根据源图层或下方合成结果的明暗控制可见性，用覆盖贴图单独调整消除锯齿效果。

1. 选中图层，单击 **图层** 面板的齿轮打开 **混合选项**。在 **混合范围** 中选整体或单个通道。**输入** 从暗到亮，**输出** 决定对应的可见性。

2. 在 **源图层范围** 压低左侧节点，淡出源图层暗部。在上端附近添加节点，固定应保持不透明的色调。

![混合范围与边缘覆盖 · 源图层范围 · 基本成分范围 · 覆盖贴图](./assets/controls.svg)

3. 在 **基本成分范围** 压低右侧节点，让下方亮部透出。横向拖动控制过渡宽度。关闭 **线性** 可改用曲线过渡。

4. **覆盖贴图** 重新映射边缘像素的覆盖率。将线拉平至顶部可关闭抗锯齿。RGB 文档的 **混合 Gamma** 改变中间色调混合，1.0 对应线性 RGB，2.2 对应常规 sRGB 混合。
