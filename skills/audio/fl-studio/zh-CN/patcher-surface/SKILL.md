---
name: fl-studio-patcher-surface
title: "Patcher 控制面板宏旋钮"
description: "开放参数端口，让一个宏旋钮驱动多个目标，并用公式反转其中一路。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Patcher", "Control Surface", "宏旋钮"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Fruity Formula Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Formula%20Controller.htm"
---

# Patcher 控制面板宏旋钮

1. 在 Patcher 打开 Surface，开启 Edit，点击【+ > 旋钮】选择样式。右键点击控件重命名，退出编辑即可旋转。

2. 在内部原生插件右键点击目标旋钮 >【激活】。VST 则在 Map 右键点击模块 >【输入 > 参数】，选择公开参数。

3. 在 Map 将 Surface 控件的红色输出拖到红色参数输入。再从该输出拖到第二个输入，就能同步控制两者。

![控制面板 → 两条红色连线 · 直连 → a · 公式 → 1 − a](./assets/diagram.svg)

4. 要反向运动可添加 Fruity Formula Controller。激活输入 a 和控制器输出，将 Surface 连到 a 并编译 1-a。用计算结果替换第二个目标的直连线。

5. 公式 `0.2+0.6*a` 可限定到 20%–80%。返回 Surface，退出编辑后右键点击宏旋钮，创建一个宿主自动控制剪辑。
