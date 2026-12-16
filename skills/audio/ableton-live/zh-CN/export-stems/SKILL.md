---
name: ableton-live-export-stems
title: "导出音频/视频与对齐分轨"
description: "选择总轨或各轨推子后输出，控制分轨是否包含返送与总轨效果。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["导出音频/视频", "分轨", "渲染轨道"]
sources:
  - title: "Ableton · Live 12 · 管理文件和 Set"
    url: "https://www.ableton.com/zh-cn/live-manual/12/managing-files-and-sets/#exporting-audio-and-video"
  - title: "Ableton · Live 12 · Session 界面"
    url: "https://www.ableton.com/zh-cn/live-manual/12/session-view/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 导出音频/视频与对齐分轨

导出跟随实际播放，包括接管轨道的 Session Clip。只导出时间线时先按 **F10**【返回 Arrangement】。

1. 在 Arrangement 选取包含尾音的时间范围，并按需选中轨道。按 **⇧⌘R**（**Ctrl+Shift+R**）打开【文件 > 导出音频/视频】。

2. 核对【渲染起始】与【渲染长度】。在【渲染轨道】选 `Main`（旧称 Master）获得总轨推子后混音，或指定单轨输出。

3. 【所有单独轨道】按有音频输出的轨道生成等长对齐文件，包含返送轨道。【只包含已选轨道】仅处理打开对话框前选中的轨道。

![渲染轨道的选择](./assets/diagram.svg)

4. 【包含返送和总轨效果】将共用处理写入各分轨。混合时避免重复叠加湿声与独立返送，或同时叠加编组及其成员。

5. 保留原有电平比例时关闭【标准化】。Arrangement 中有视频 Clip 时可开启【创建视频】，在音频之外生成视频。
