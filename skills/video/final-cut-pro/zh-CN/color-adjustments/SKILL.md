---
name: final-cut-pro-color-adjustments
title: "颜色调整与曝光动画"
description: "建立可编辑的自动校正，用关键帧补偿光线变化。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["颜色调整", "优化光线和颜色", "关键帧"]
sources:
  - title: "Apple · 使用“颜色调整”效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver21fdaa1d9/mac"
  - title: "Apple · 为色彩校正添加关键帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vere6ff000b0/mac"
  - title: "Apple · 添加色彩校正效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver9f5631358/mac"
---

# 颜色调整与曝光动画

每个校正有独立的关键帧控制。将动态曝光放在单独的校正里，保留基础调色。

1. 停在代表帧，选取“修改 > 优化光线和颜色”（**⌃⌥⌘O**）。按 **⌘6** 查看“颜色调整”生成的数值。

2. 根据片段动态范围检查“控制范围”。“光线”和“颜色”旁的优化按钮可分别重新分析。

![固定底色，动态补偿，基础调色、曝光、时间](./assets/diagram.svg)

3. 按 **⌥⌘O** 再加一项“颜色调整”。播放头停在光线变化前，点按该校正的菱形按钮。

4. 移到变化后。调“曝光”对高光影响更强，调“亮度”改变整体明暗。第二个关键帧处菱形变黄。

5. 按 **⌃V**，水平拖动校正关键帧。间距越小，补偿变化越快。
