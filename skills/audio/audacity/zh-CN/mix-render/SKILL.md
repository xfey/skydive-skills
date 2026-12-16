---
name: audacity-mix-render
title: "混音渲染与浮点余量"
description: "将轨道设置写入混音，保留可编辑原轨，控制整数格式导出前的峰值。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["混音并渲染", "混音并渲染到新轨道", "32 位浮点"]
sources:
  - title: "Audacity Manual · Mixing Audio Tracks"
    url: "https://manual.audacityteam.org/man/mixing.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity Manual · Sample Format - Bit Depth"
    url: "https://manual.audacityteam.org/man/sample_format_bit_depth.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 混音渲染与浮点余量

两个等幅同相信号相加会提升约 6 dB。两个相同的 −4 dBFS 峰值叠加可达约 +2 dBFS。

1. 选中源轨并平衡音量、声像和包络。即使只选部分时间，混音也会处理**整轨**。

2. `轨道 > 混音 > 混音并渲染` 替换选中的原轨。立体声源或偏离中心的单声道轨会生成立体声结果。

3. 同一子菜单的 `混音并渲染到新轨道` 保留原轨。**⌘⇧M**（**Ctrl+Shift+M**）仅限 `完整`。

![两个声源 各 −4 dBFS，浮点求和 约 +2 dBFS，输出衰减 −3 dB → 约 −1 dBFS](./assets/diagram.svg)

4. 试听或导出新轨时对源轨启用 `静音`。两条路径同时播放会再次叠加混音。

5. 32 位浮点可保留超量程采样。导出整数 PCM 前将峰值降到 0 dBFS 以下。录入时已削平的峰顶无法靠降增益恢复。
