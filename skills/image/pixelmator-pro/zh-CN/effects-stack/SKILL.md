---
name: pixelmator-pro-effects-stack
title: "效果顺序、蒙版与可复用预置"
description: "调整实时效果顺序，用独立图层蒙版限制单项效果。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["效果图层", "蒙版", "预置"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中添加和管理效果"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix6zmny4xl5/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中使用效果预置"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixbd56cea3f/mac"
  - title: "Color adjustments and effects layers"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/work-with-layers/color-adjustments-and-effects-layers"
  - title: "在 Mac 版 Pixelmator Pro 中添加和编辑位图蒙版"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix9feaf6a04/5.0/mac/27"
---

# 效果顺序、蒙版与可复用预置

1. 按 `F`，点按“添加效果”，选择类别及效果。直接添加的效果保留在所选内容层，仍可编辑。空图层和颜色调整图层不适用。

2. 上下拖移效果块。面板按**从下到上**处理。模糊放在图案上方会柔化图案，图案位于模糊上方时仍清晰。

3. 按 `⇧⌘F` 添加效果图层，处理下方所有层。按住 ⌥ 点按“效果”顶部的添加按钮可将新层剪裁到一个基准层。

![先模糊后加图案 / 先加图案后模糊 / 蒙版限制效果](./assets/diagram.svg)

4. 要单独遮罩某项效果，只将该项放在独立效果层。在“图层”点按“蒙版 > 添加蒙版”，在要显示原图的区域涂黑。

5. 按住 `⌃M` 查看原图。按住 ⌃ 点按图层，选“效果 > 拷贝效果”，再在目标层选择“粘贴效果”。

6. 点按缩略图上方的“更多 > 添加预置”保存整套效果。以后点按集合中的缩略图即可复用。
