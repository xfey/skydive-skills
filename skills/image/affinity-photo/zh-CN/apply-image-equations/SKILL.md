---
name: affinity-photo-apply-image-equations
title: "应用图像的源与目标方程式"
description: "通过通道运算把外部图像或另一图层与目标像素混合。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["应用图像", "方程式", "通道", "加载图像", "目标", "红色输出"]
sources:
  - title: "Affinity Photo 2 · 应用图像"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Filters/imageBlending.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 应用图像的源与目标方程式

通过通道运算把外部图像或另一图层与目标像素混合。

1. 按 **⌘J**（**Ctrl+J**）复制目标像素图层。打开 **滤镜 > 应用图像**。单击 **加载图像** 或从 **图层** 面板拖一层到对话框上。

2. 分别控制 **水平缩放到合适大小** 和 **垂直缩放到合适大小**。两项都关闭可保留原尺寸。启用 **使用当前图层作为源** 可在目标自身通道间运算。

![应用图像的源与目标方程式 · 加载图像 · 目标 · 红色输出](./assets/controls.svg)

3. 启用 **方程式**，将 **方程颜色空间** 设为 RGB。S 表示源，D 表示目标。红色栏输入 `(SR+DR)/2` 取两个红通道的平均值。绿色和蓝色分别填 `DG`、`DB` 保持原值。

4. 设置 **混合模式** 和 **不透明度** 控制最终混合。**应用** 将结果写入单层，之后无法在该结果中单独调节载入的源。
