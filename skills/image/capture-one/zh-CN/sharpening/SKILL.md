---
name: capture-one-sharpening
title: "边缘锐化、阈值与光晕抑制"
description: "锐化提高边缘两侧的局部反差。按 100% 查看以区分边缘细节和噪声。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["锐化", "数量", "半径", "阈值", "光晕抑制", "Sharpening", "Amount", "Radius", "Threshold", "Halo Suppression"]
sources:
  - title: "Adjusting sharpening in the Sharpening tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002606917-Adjusting-sharpening-in-the-Sharpening-tool"
  - title: "Overview of sharpening workflow"
    url: "https://support.captureone.com/hc/en-us/articles/360002606817-Overview-of-sharpening-workflow"
  - title: "Overview of output sharpening"
    url: "https://support.captureone.com/hc/en-us/articles/360002636397-Overview-of-output-sharpening"
---

# 边缘锐化、阈值与光晕抑制

锐化提高边缘两侧的局部反差。按 100% 查看以区分边缘细节和噪声。

1. 打开**细化 > 锐化**。用**数量**调边缘反差，同时观察查看器或对焦工具。默认值随源文件机型变化。

2. 细纹理用较小**半径**，较粗边缘可加大。明暗边带变宽后重新平衡数量。

![数量 (边缘反差) · 半径 (边缘宽度) · 光晕抑制 (减小过冲)](./assets/controls.svg)

3. **阈值**可从 0–1 起调。提高阈值可排除平坦区微小明暗差，同时保留明显边界的锐度。

4. 若出现明暗轮廓，提高**光晕抑制**。仍有轮廓则缩小半径。按成品尺寸进行的锐化留给导出配方。
