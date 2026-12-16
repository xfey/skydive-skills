---
name: pixelmator-pro-channel-monochrome
title: "通道混合器、黑白与彩色单色化"
description: "重新混合 RGB 输入，控制灰阶分离度，或用单色渲染整段明暗。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["通道混合器", "黑白", "彩色单色化"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中混合颜色通道"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix5315004bc/mac"
  - title: "在 Mac 版 Pixelmator Pro 中将图像转换为单色"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix96b22cf98/5.0/mac/27"
---

# 通道混合器、黑白与彩色单色化

1. 按 `A` 打开“颜色调整 > 通道混合器”。红、绿或蓝标签选择**输出**通道，三个滑块控制输入通道的权重。

2. 例如在红色标签设红 80%、绿 20%，蓝和常量均为零。只有红色输出变为 0.8R + 0.2G，中性灰仍保持中性。

3. “常量”整体偏移该通道。提高蓝通道常量会偏蓝，降低则偏黄。偏移也作用于黑色，需留意深灰区域。

![RGB 输入 / 加权灰阶 / 单色着色](./assets/diagram.svg)

4. 开启“黑白”把 RGB 混合成一组亮度。初调时让三项权重合计不超过 100%，减少高光溢出。

5. 提高“色调”可提亮原先饱和度高的区域。降低“强度”则保留部分色彩。

6. 要生成带色灰阶，启用“彩色单色化”，从色池或画布取样，再调整强度。不同原色会统一到同一色相。
