---
name: davinci-resolve-magic-mask-title
title: "用神奇遮罩 2 制作人物遮挡文字"
description: "在 Studio 20 中把抠出的人物叠在 Text+ 上方，将蓝色键信号连接到 Alpha 输出。"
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

# 用神奇遮罩 2 制作人物遮挡文字

人物走过标题时，V1 提供完整底图，V3 仅把人物盖回文字上方。

1. 按 **Shift+4** 到 `剪辑` 页，按住 **Option**（Windows **Alt**）将 V1 视频垂直拖到 V3，首尾吸附对齐。在 V2 放入 `特效 > 字幕 > Text+`，让文字横跨人物。

![底图、文字和人物前景三轨对齐](./assets/stack.svg)

2. 按 **Shift+6** 到 `调色` 页选中 **V3** 片段。打开 `AI 神奇遮罩 2`，在清晰帧用加号点躯干，再用减号点手臂之间误选的背景，点击 `切换遮罩叠加`。
3. 点击 `正向跟踪与反向跟踪`。个别帧漏选或多选时用加减画笔逐帧修补。连续多帧出错时改取样点，重新跟踪该段。
4. 右键点击节点区空白处，选 `添加 Alpha 输出`。把遮罩节点右侧的蓝色方口拖到最右边的蓝色输出，保留绿色图像连线，再关闭遮罩叠加显示。

![V3 的绿色图像和蓝色键信号分别输出](./assets/alpha.svg)

5. 标题完全消失时，暂时关闭 V1 和 V2。V3 应只剩人物，若仍是完整画面，检查蓝线是否接通、蒙版是否全白。
