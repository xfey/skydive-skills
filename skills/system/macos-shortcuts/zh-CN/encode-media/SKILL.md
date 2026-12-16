---
name: macos-shortcuts-encode-media
title: "编码媒体的音频、视频与速度设置"
description: "提取音轨，或在存储前指定视频尺寸与播放速度。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["编码媒体", "仅音频", "HEVC", "速度"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "输入类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd7644168e1/7.0/mac/26"
  - title: "共享操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdaf74d75a5/7.0/mac/26"
---

# 编码媒体的音频、视频与速度设置

提取音轨，或在存储前指定视频尺寸与播放速度。

1. 搜索**编码媒体**，选择音频或视频文件并展开卡片。共享表单快捷指令可在接收操作中允许**媒体**输入。

2. 启用**仅音频**来提取声音。需要压缩音频时选 **M4A**，需要未压缩输出时可选 **AIFF**。

3. 关闭**仅音频**后打开**大小**。可选择分辨率预设，接收端播放器支持时也可选 HEVC 选项。

![仅音频 — M4A • AIFF · 视频 — HEVC 预设 · 速度 — 2 倍速 → 时长减半](./assets/diagram.svg)

4. 将**速度**设为正常以保留时长，或选择快放或慢放。60 秒的来源以 2 倍速播放时约为 30 秒。

5. 将编码后的记号传给**存储文件**。只修改文件扩展名不会改变实际视频编码。
