---
name: photoshop-protected-content-aware-scale
title: "内容识别比例的保护通道与缩放控制"
description: "指定缩放基点，调节常规缩放与内容识别缩放的比例，用 Alpha 通道保护指定区域。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [内容识别比例, 保护, Alpha 通道, 画幅]
sources:
  - title: "在 Photoshop 中使用内容识别比例 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/preserve-visual-content-when-scaling-images.html"
  - title: "在 Photoshop 中缩放时保护内容 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/specify-content-to-protect-when-scaling.html"
---

# 内容识别比例的保护通道与缩放控制

内容识别比例把形变集中到细节较少的区域。检查直线是否弯曲，重复图案的间距是否均匀。

1. 按 **Cmd+J**（Windows **Ctrl+J**）复制像素层并隐藏原层。用 **套索工具（L）** 圈出需要保持比例的区域。
2. 选 `选择 > 存储选区`，新通道命名为 **保留**。按 **Cmd+D**（Windows **Ctrl+D**）取消选区。在 **通道** 中，保护区应为白色。
3. 回到 RGB 复合通道。选 `编辑 > 内容识别比例`，或按 **Shift+Option+Cmd+C**（Windows **Shift+Alt+Ctrl+C**）。在 **保护** 中选 **保留**。**保护肤色** 可自动保护接近肤色的区域。

![保护主体缩放，原图，保留通道，宽度 85%](./assets/diagram.svg)

4. 在选项栏的参考点定位器中选固定基点。解除 **宽、高** 链接，拖动侧边手柄或输入百分比进行单轴缩放。
5. **数量** 从常规缩放（**0%**）过渡到完全按内容缩放（**100%**）。局部变形明显时降低数值，按 **Return**（Windows **Enter**）提交。

![内容识别比例，白色，黑色，缩放](./assets/settings.svg)
