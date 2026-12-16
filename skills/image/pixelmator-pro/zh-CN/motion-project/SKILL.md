---
name: pixelmator-pro-motion-project
title: "Motion 项目与视频渲染导出"
description: "将可编辑图层发送至 Motion，或按目标帧率渲染定时合成。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["Motion 项目", "motn", "帧率", "MP4"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "在 Mac 版 Pixelmator Pro 中处理视频图层"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix7fee5c66d/mac"
  - title: "Export and share images"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images"
---

# Motion 项目与视频渲染导出

1. 选择“文件 > 导出”（⌘E），选“Motion 项目”（`.motn`），以便在 Motion 中继续制作动画。导出结果为带时间线的项目。

2. 分开保留文本、基本或复杂形状、图像层及投影。Motion 支持这些内容。打开的 SVG 也可按此方式导出。

3. 将帧率设为接收时间线的帧率，以秒输入时长。24 帧每秒时，两秒为 48 帧。在 Motion 中检查特殊处理的位置与外观。

![图层堆叠 / 24 帧每秒 × 2 秒 / 48 帧](./assets/diagram.svg)

4. 需要渲染合成时选中视频图层，按空格键预览。在“更多 > 高级设置”查看开始延迟与各片段结束后保留静帧、隐藏或循环的行为。

5. 有视频内容时，可选 MP4 输出压缩副本，设置质量、帧率和尺寸。要选择压缩类型，可选 QuickTime 影片。

6. 用渲染副本固定回放外观。将 PXD 与 Motion 项目一并保留，方便回到源文稿修改图层效果。
