---
name: capcut-transparent-overlay-export
title: "透明视频导出与通道检查"
description: "单独保留动态图形，选择支持透明通道的导出选项，在深浅两种底色上回导检查。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [透明通道, 透明背景, MOV, 叠加素材, 导出]
sources:
  - title: "CapCut PC: Export Video with Transparent Background (Alpha Channel) · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=E0Qa7xsNaqU"
  - title: "How to Export Transparent Video in CapCut PC | MOV Format (2026 Step by Step Guide) · Claritics"
    url: "https://www.youtube.com/watch?v=og1ohhJ2ZZ0"
  - title: "剪映三個常用小技巧‖一鍵輸出透明影片 圖片‖給每段文字分別添加不同特效‖剪映製作純色背景 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=TPmgyTaujLQ"
---

# 透明视频导出与通道检查

**MOV** 是封装格式。保留透明像素需要编码支持且导出时写入透明通道，可选组合因版本和平台而异。

1. 在草稿副本中隐藏底片、纯色层，清除 **背景填充**。只显示动态标题或抠像层，用 **I、O** 限定范围。

2. 打开 `导出 > 视频导出`，在 **格式** 选 **MOV**，查看 **编码**。有透明通道或透明背景选项时启用，例如支持时选带透明通道的 **ProRes 4444**。

![透明棋盘示意与深浅底回导效果](./assets/comparison.svg)

3. 试导几秒，回导后放在先浅后深的两张色卡上方。两种底色都应从空处透出。只看播放器黑底无法判断是否透明。

4. 当前版本只能导出不透明视频时，复制草稿复用复合片段。硬边图形也可垫反差色，接收端再用 **色度抠图**，半透明阴影会有损失。
