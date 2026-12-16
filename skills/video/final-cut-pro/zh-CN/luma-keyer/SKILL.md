---
name: final-cut-pro-luma-keyer
title: "亮度抠像器的阈值与透明度"
description: "颜色难以区分图层时，按亮度生成透明度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["亮度抠像器", "遮罩工具", "亮度"]
sources:
  - title: "Apple · 使用“亮度抠像器”效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver40b0028e/mac"
  - title: "Apple · 最终确定抠像"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8e5eacd/mac"
  - title: "Apple · 选取混合模式"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver42a1361eb/mac"
---

# 亮度抠像器的阈值与透明度

亮度图形限定明暗区间，过渡带产生半透明像素。

1. 按 **Q** 将前景连接到背景上方。按 **⌘5** 添加“亮度抠像器”，切换到“遮罩”显示。

2. 观察遮罩并移动亮度图形控制柄。要保留的细节呈白色，要去除的区域呈黑色。若相反则反转。

![亮度 → 不透明度，硬阈值、柔和过渡](./assets/diagram.svg)

3. 加宽斜坡保留柔和灰边，收窄则得到硬阈值。用“遮罩工具”填小孔或收紧边界。

4. 切回“复合”，遮罩干净后调整“光融合”。可另加“绘制蒙版”，排除亮度相同的无关区域。
