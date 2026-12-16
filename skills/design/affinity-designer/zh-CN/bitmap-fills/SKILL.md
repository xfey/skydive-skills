---
name: affinity-designer-bitmap-fills
title: "位图平铺、延伸与缩放"
description: "定位纹理，控制平铺方式及调整对象大小时的纹理缩放。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["零", "环绕", "镜像", "位图", "随对象缩放"]
sources:
  - title: "Affinity Designer 2 · 渐变工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_gradient.html"
  - title: "Affinity Designer 2 · 渐变和位图填充"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/gradientEditor.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 位图平铺、延伸与缩放

定位纹理，控制平铺方式及调整对象大小时的纹理缩放。

1. 选中形状，用**渐变工具 (G)** 把**上下文**设为**填充**，选**类型 > 位图**。加载图像后选**延伸 > 零**，用中心节点定位单份图像。

2. 拖动端部手柄分别调整两轴尺寸。启用**保持填充纵横比**可联动两轴。**旋转渐变**以 90° 为步长旋转位图。

![位图平铺、延伸与缩放 · 零 · 环绕 · 镜像](./assets/controls.svg)

3. **环绕**重复平铺，**镜像**交替翻转相邻边，**重复**连续排列图案。缩短手柄跨度可在同一边界内容纳更多图块。

4. **随对象缩放**让纹理与形状同缩放，取消后纹理尺寸固定。**质量**中的**最接近**保留像素硬边，**双线性**或 **Lanczos3** 进行插值。
