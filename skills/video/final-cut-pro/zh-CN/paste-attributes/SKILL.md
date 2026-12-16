---
name: final-cut-pro-paste-attributes
title: "粘贴属性、关键帧时序与效果预置"
description: "将选定参数传递给不同时长的片段。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["粘贴属性", "拉伸以适合", "视频效果预置"]
sources:
  - title: "Apple · 在片段之间拷贝效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3029fc422/mac"
  - title: "Apple · 保存视频效果预置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver462c2078f/mac"
  - title: "Apple · 拷贝并粘贴关键帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc32e6a04c/mac"
---

# 粘贴属性、关键帧时序与效果预置

关键帧既可保持时间偏移，也可随目标时长等比缩放。

1. 按 **⌘C** 拷贝时间线片段，选中目标后选“编辑 > 粘贴属性”（**⇧⌘V**）。展开视频或音频属性，只勾选需要的行。

2. 选“保持”保留关键帧相对开头的偏移。源片段第二秒的点在较长目标上仍位于第二秒。

![从四秒复制到六秒，源片段、保持、拉伸以适合](./assets/diagram.svg)

3. 选“拉伸以适合”缩放时序。四秒片段中点的关键帧粘贴到六秒片段后位于第三秒。

4. 按 **⌥⌘V** 直接粘贴效果，无需逐项选择属性。按 **⇧⌘X** 可移除指定属性。

5. 重复使用时选“文件 > 保存视频效果预置”，选择参数和类别，之后按 **⌘5** 即可找到预置。
