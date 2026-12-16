---
name: pixelmator-pro-refine-selection
title: "用选择和蒙版处理柔边、发丝与毛发"
description: "分别控制轮廓圆度、边缘羽化与扩张，再按图像细节优化边缘。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["选择和蒙版", "智能优化", "柔和度"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中修改选区"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix6e781ba66/mac"
  - title: "在 Mac 版 Pixelmator Pro 中将选区转换为蒙版"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/d75p183x6p5k/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中添加和编辑位图蒙版"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix9feaf6a04/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中净化图像颜色"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixb5695f282/mac"
---

# 用选择和蒙版处理柔边、发丝与毛发

1. 有选区时选“编辑 > 选择和蒙版”（⌥⌘R）。叠层标出未选像素。已有蒙版时按住 ⌃ 点按缩略图并选“调整蒙版”。

2. 提高“圆度”可平滑细小折线，也会磨圆拐角。几何尖角处宜保留较低数值。

3. “柔和度”使边缘透明度渐变。向右拖“展开”扩大区域，向左拖收缩轮廓以去掉杂边。

![圆滑拐角 / 羽化边缘 / 向外展开](./assets/diagram.svg)

4. 点按“智能优化”检测发丝或毛发。自动优化的快捷键为 `⌥⇧⌘R`。过度平滑会抹掉找回的细丝。

5. 选“调整画笔边缘”。调整“画笔大小”使笔刷跨过不确定的边缘，在选区中用加号补回细节，用减号去掉溢出区域。

6. 将“输出”设为“选区”以继续选择，设为“蒙版”作用于当前层，或用“新建带蒙版的图层”生成带蒙版副本。点按“应用”。若仍有杂色边缘，选中内容层，选“格式 > 图像 > 净化颜色”。
