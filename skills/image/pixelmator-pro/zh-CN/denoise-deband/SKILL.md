---
name: pixelmator-pro-denoise-deband
title: "降噪与去色带分屏对比"
description: "分别处理随机噪点和渐变中的阶梯色带。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["降噪", "去色带", "色彩深度"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中移除图像中的色带"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix8742a8b3c/5.0/mac/27"
  - title: "在 Mac 版 Pixelmator Pro 中自动减少图像噪点"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixb11dfe403/mac"
  - title: "在 Mac 版 Pixelmator Pro 中更改图像的色彩深度"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa0ae0513d/5.0/mac/27"
---

# 降噪与去色带分屏对比

1. 按 `⌘1` 查看图像层。平坦色块中的随机颗粒用“降噪”，沿明暗渐变出现的等高线状条带用“去色带”。

2. 选“格式 > 降噪”（⌃⇧D）。拖移竖直分隔线扫过细纹，左侧显示原图，右侧显示处理结果。

3. 拖动底部工具栏的“降噪强度”。若细丝也随噪点一起消失，适当降低强度，再点按“完成”。

![随机噪点 / 色带 / 平滑渐变](./assets/diagram.svg)

4. 处理色带前，先在“图像 > 色彩深度”选择“16 位/通道”，为校正提供更细的色阶。只提高位深无法还原已丢失的层次。

5. 选“格式 > 去色带”（⌃⇧B）。将分隔线拖过色带，点按“完成”。这里对比的是自动平滑结果。

6. 也要检查导出的渐变。即使工作图像平滑，索引调色板或过强压缩仍可能重新引入色带。
