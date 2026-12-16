---
name: davinci-resolve-custom-curve-channels
title: "自定义曲线的通道联动与强度"
description: "用锚点塑造对比度，解除 RGB 通道联动，并在保留曲线形状的前提下缩放校正强度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["自定义曲线", "YRGB", "对比度", "联动"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3108–3117"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3108"
---

# 自定义曲线的通道联动与强度

对角线将横轴输入映射至纵轴相同的输出。曲线越陡，局部对比度越大。水平段会抹平相应的层次。

1. 按 **Shift+6** 到调色页，打开 `曲线 > 自定义`。在面板菜单选默认锚点，或点击对角线加点。右键点击控制点可移除。

2. 固定中点，下压四分之一处，上提四分之三处形成 S 曲线。向上拖动左端点可抬高黑位。

3. 关闭链条形联动按钮。选 **Y** 调亮度，选 **R、G、B** 单独调通道。在某段降低蓝色会使该段偏黄。

![S 形对比度曲线与低于对角线的蓝通道曲线](./assets/diagram.svg)

4. 用面板菜单的复制到红、绿、蓝通道命令将当前曲线复制到指定通道，替换其原有形状。

5. 各通道强度滑块在原始对角线与所画曲线之间混合。**100** 完全应用，**0** 取消效果并保留控制点。
