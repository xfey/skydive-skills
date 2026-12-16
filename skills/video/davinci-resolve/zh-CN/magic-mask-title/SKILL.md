---
name: davinci-resolve-magic-mask-title
title: "AI 神奇遮罩 2 跟踪与 Alpha 输出接线"
description: "在 Studio 中跟踪选区、逐帧修补，并将键信号与 RGB 分开输出到时间线合成。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [神奇遮罩, Alpha 输出, Text+, 文字遮挡, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 调色师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Colorist-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 139 · Magic Mask"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · AI Magic Mask in Resolve 20"
    url: "https://www.youtube.com/watch?v=DmQKedj3r2E"
---

# AI 神奇遮罩 2 跟踪与 Alpha 输出接线

遮罩限制节点的校正范围。**Alpha 输出** 将键用作片段的不透明度，使下方轨道透过未选区域。

1. 按 **Shift+4** 到 `剪辑` 页，将前景放在背景上方。需要夹入图形时，按住 **Option**（Windows **Alt**）把 V1 垂直拖动复制到 V3，V2 放入 `特效 > 字幕 > Text+`。

![底图、文字和人物前景三轨对齐](./assets/stack.svg)

2. 按 **Shift+6** 到 `调色` 页，选中前景片段，打开 `AI 神奇遮罩 2`。用加号点选要保留的区域，减号排除多选部分，点击 `切换遮罩叠加`。
3. 点击 `正向跟踪与反向跟踪`。个别帧漏选或多选时用加减画笔逐帧修补。连续多帧出错时改取样点，重新跟踪该段。
4. 右键点击节点区空白处，选 `添加 Alpha 输出`。把遮罩节点右侧的蓝色方口拖到最右边的蓝色输出，保留绿色图像连线，再关闭遮罩叠加显示。

![V3 的绿色图像和蓝色键信号分别输出](./assets/alpha.svg)

5. 白色保留上层，黑色露出下层。整幅画面仍不透明时，检查蓝色连线和遮罩是否全白。
