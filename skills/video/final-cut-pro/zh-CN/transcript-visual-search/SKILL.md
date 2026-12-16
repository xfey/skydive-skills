---
name: final-cut-pro-transcript-visual-search
title: "听写文本搜索与视觉搜索过滤器"
description: "在已分析的媒体中查找说过的短语和画面动作。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "12+"
category: video
lang: zh-CN
os: [macos]
tags: ["听写文本搜索", "视觉搜索", "分析"]
sources:
  - title: "Apple · 查找片段和项目"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver65764b45/mac"
  - title: "Apple · 视频分析选项"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb6acc101/mac"
  - title: "Apple · 创建智能精选"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2833eb5b/mac"
  - title: "Apple · Final Cut Pro 发布说明"
    url: "https://support.apple.com/zh-cn/102825"
---

# 听写文本搜索与视觉搜索过滤器

Final Cut Pro 12 加入这两类搜索。两者均需要 Apple 芯片。分析在后台运行，可用语言随版本而异。

1. 选择事件并点按浏览器放大镜。输入短语，将搜索栏菜单从“全部”改为“听写文本”，排除名称与注释。

2. 选“包括”查找实际说出的词，或选“关于”查找相关短语。多通道片段仅分析第一通道的语音。

![浏览器搜索类别，搜索、听写文本 · 语音、视觉 · 动作、所有文本 · 元数据](./assets/diagram.svg)

3. 选“视觉”，输入物体和动作描述。浏览结果，用 **I** 和 **O** 标记可用区段。

4. 按 **⌘F**，添加“文本”条件并选择“听写文本”或“视觉”，再叠加评价条件。保存为智能精选可纳入后续匹配项。

5. 在“Final Cut Pro > 设置 > 导入 > 转写”选择分析语言。按 **⌘9** 在后台任务中查看分析进度。复合片段不参与此类分析，需搜索原始素材。
