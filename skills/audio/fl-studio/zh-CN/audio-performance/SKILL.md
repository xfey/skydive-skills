---
name: fl-studio-audio-performance
title: "音频缓冲与智能禁用"
description: "平衡监听延迟与处理时间，让需连续运行的插件保持启用。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["缓冲长度", "智能禁用", "ASIO"]
sources:
  - title: "Image-Line · Audio settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/envsettings_audio.htm"
  - title: "Image-Line · Optimizing FL Studio Performance"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/app_opt.htm"
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
---

# 音频缓冲与智能禁用

1. 打开【选项 > 音频设置】（**F10 > 音频**），选择音频设备。macOS 调整缓冲长度，Windows 的 ASIO 驱动可用显示 ASIO 面板调整。

2. 单个缓冲的毫秒数为 1000 × 采样点数 / 采样率。减小可降低监听延迟。播放中若欠载计数上升，可增加长度。往返延迟还包含其他环节。

3. 启用多线程音源与混音器处理以分配独立路径。长串联效果链中各级仍要等待上一级完成。

![128 个采样点 → 48 kHz 时 2.67 毫秒 · 512 个采样点 → 48 kHz 时 10.67 毫秒 · 智能禁用 → 空闲时暂停运算](./assets/diagram.svg)

4. 在音频设置开启智能禁用，再执行【工具 > 宏 > 为所有插件切换智能禁用】。宏设置各插件标记，全局开关决定标记是否生效。

5. 若延迟尾音被截断或同步效果重新起动，在该插件封装器菜单取消智能禁用。其他空闲乐器仍可暂停运算。
