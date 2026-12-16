---
name: final-cut-pro-three-point-edits
title: "三点编辑与反向时序覆盖"
description: "用首帧或尾帧定位剪辑，可单独送入视频或音频。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["覆盖", "源媒体", "反向时序"]
sources:
  - title: "Apple · 三点编辑指南"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verf44671a73/mac"
  - title: "Apple · 仅添加片段的视频或音频"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver1632d091/mac"
  - title: "Apple · 覆盖片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4e30026/mac"
---

# 三点编辑与反向时序覆盖

三个标记点决定第四个边界。两个点限定时长，第三个点决定位置。

1. 用 **I** 和 **O** 标记源范围。在时间线按 **⌥X** 清除旧范围，停在目标起点。按 **S** 关闭浏览可避免浏览条改变落点。

2. 按 **W** 插入并推后后续帧，按 **D** 按源时长覆盖，按 **E** 追加到故事情节末尾。

![同一落点，两种对齐方式，D · 起点、⇧D · 终点、播放头](./assets/diagram.svg)

3. 停在预定终点并按 **⇧D** 反向覆盖。按 **⇧Q** 以相同的终点连接片段。

4. 若需保留目标区间，在时间线上标出入点和出点，再指定源起点。按 **D** 从该处取足源帧填入范围。

5. 编辑前按 **⇧2** 仅取视频，按 **⇧3** 仅取音频。按 **⇧1** 恢复音视频。源媒体模式会沿用到下次编辑。
