---
name: pixelmator-pro-load-transform-selection
title: "加载、反向选择与转换为形状"
description: "将图层透明度或灰度载入为选区，单独变换轮廓并转成形状。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["加载选择", "反向选择", "转换为形状"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中创建智能选区"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "在 Mac 版 Pixelmator Pro 中修改选区"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix6e781ba66/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 加载、反向选择与转换为形状

1. 按住 ⌘ 点按图层缩略图，或用“编辑 > 加载选择”（⌥⌘L）载入不透明区域。全不透明照片会选中整个矩形。

2. 要用亮度控制选取程度，按 `⇧⌥⌘L` 载入灰度选区。亮部选取程度高于暗部。

3. “编辑 > 反向选择”（⇧⌘I）交换选区内外。单按 `⌘I` 会反转图像颜色。

![图层透明度 / 反向区域 / 矢量轮廓](./assets/diagram.svg)

4. 在选择工具的“新建”模式中按方向键移动 1 像素，加按 ⇧ 移动 10 像素。按住 ⌃ 点按内部，选“变换选择”调整边界。

5. 按住 ⇧ 拖移选区控制柄以约束比例。看不到控制柄时，启用“显示 > 叠层 > 图层和选择控制柄”。

6. 选“格式 > 转换为形状”生成矢量轮廓。需要连续透明度时改用蒙版。按 `⌘D` 取消当前选区。
