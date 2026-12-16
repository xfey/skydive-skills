---
name: final-cut-pro-spatial-conform
title: "空间符合与竖屏智能符合"
description: "选择缩放规则，在新宽高比下为偏离中心的内容重新构图。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["空间符合", "智能符合", "填充"]
sources:
  - title: "Apple · 符合帧大小和帧速率"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3363b44e/mac"
  - title: "Apple · 创建项目的正方形或竖屏版本"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8bad7adc6/mac"
  - title: "Apple · 通过“智能符合”调整构图"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver26664d93f/mac"
---

# 空间符合与竖屏智能符合

空间符合决定初始缩放比例，智能符合分析裁剪位置。

1. 选中项目，使用“编辑 > 将项目复制为”。选择“垂直”或“方形”，启用“智能符合”进行首次构图。

2. 对大小不匹配的片段打开“视频检查器 > 空间符合 > 类型”。“适合”显示完整源画面，可能留黑边。“填充”覆盖画幅，裁掉多余部分。

![横向素材放入竖屏项目，适合、填充、无 · 原始大小](./assets/diagram.svg)

3. “无”保留原始像素大小。3840 × 2160 画面居中放入 1920 × 1080 项目，缩放 100% 时宽高各显示一半。

4. 选中镜头运行“修改 > 智能符合”。自动取景偏离目标时按 **⇧T** 修正位置，移动主体可用关键帧跟随。
