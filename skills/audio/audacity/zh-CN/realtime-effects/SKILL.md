---
name: audacity-realtime-effects
title: "实时效果器链、主效果器与渲染"
description: "将轨道处理送入总混音，按级旁通，并选择写入音频的时机。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["实时效果器", "主效果器", "VST3", "AU", "LV2"]
sources:
  - title: "Audacity Manual · Track Control Panel and Vertical Scale"
    url: "https://manual.audacityteam.org/man/track_control_panel_and_vertical_scale.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity Support · Using master effects & realtime effects"
    url: "https://support.audacityteam.org/audio-editing/using-realtime-effects"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 实时效果器链、主效果器与渲染

实时插入效果在播放和导出时处理整轨。菜单效果在应用时改写选区音频。

1. 在轨道面板点 `效果器`，再点 `添加效果器`。选择支持实时处理的内置效果、VST3、LV2 或 macOS 上的 Audio Unit。

2. 点击效果名可边播放边调整。拖动行改变自上而下的顺序。把均衡放在压缩前会改变触发压缩的信号。

3. 用电源按钮旁通单级或整条链。打开行内箭头菜单选 `无效果器` 可移除该级。

![轨道插入效果 均衡 → 压缩，主效果器 求和 → 限幅，菜单处理 改写选区](./assets/diagram.svg)

4. 从 3.6 起，下方的 `主效果器` 处理所有轨道的混合结果。主限幅器接收的是叠加后的峰值。

5. 局部处理时选一段，在 `效果器` 下选处理器并点 `应用`。要将整轨插入效果写入音频，选中该轨并用 `轨道 > 混音 > 混音并渲染`。
