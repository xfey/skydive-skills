---
name: after-effects-lottie-bodymovin
title: "Bodymovin：Lottie JSON 导出与资源设置"
description: "整理矢量路径，选择字形导出方式，为目标播放器打包关联资源。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Bodymovin", "Lottie", "JSON", "矢量动效", "网页动画"]
sources:
  - title: "在 After Effects 中挤出文本和形状图层"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/extruding-text-and-shape-layers/extruding-text-shapes.html"
  - title: "Lottie • After Effects and Bodymovin settings"
    url: "https://lottie.airbnb.tech/#/after-effects"
  - title: "School of Motion • Everything You Need To Know To Make Web/UI Animations With LottieFiles"
    url: "https://schoolofmotion.com/blog/everything-make-web-ui-animations-lottiefiles"
---

# Bodymovin：Lottie JSON 导出与资源设置

复制交付合成，设置为实际显示尺寸。Bodymovin 是另行安装的 After Effects 扩展。

1. 选 Illustrator 图层，用 `图层 > 创建 > 从矢量图层创建形状`。检查填充和镂空，在交付副本移除多余的隐藏 AI 层。

2. 优先用二维变换、纯色填充和描边。目标播放器不支持发光或模糊时，用半透明形状重做必要效果。背景留透明。

![矢量交付、Illustrator、形状图层、JSON 与资源](./assets/diagram.svg)

3. 打开 `窗口 > 扩展 > Bodymovin`，刷新合成列表，只勾选交付合成，指定以 `.json` 结尾的输出路径。

4. 点合成旁的齿轮。固定字样勾选 **Glyphs** 转为字形路径，免去运行时字体。动态文本则关闭并给播放器提供字体。勾选 **Demo** 生成 HTML 预览。

5. 点 **Render**。如引用 **images** 文件夹，保持相对位置连同 JSON 一起交付。在实际网页或移动端播放器检查循环接缝与蒙版，两端支持范围不同。
