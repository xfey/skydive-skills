---
name: fl-studio-clip-fades
title: "剪辑增益、淡化与交叉淡化"
description: "按分贝调整单个实例的增益，弯曲淡化线并联动重叠手柄。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["剪辑增益", "淡化手柄", "自动交叉淡化"]
sources:
  - title: "Image-Line · Audio Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_audioclip.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 剪辑增益、淡化与交叉淡化

1. 在播放列表（**F5**）启用【显示淡化】（**⇧F**，FL Studio 21 起）。上下拖底部半圆可从静音调到 +36 dB。按 **⌥**（**Alt**）点击重置增益。

2. 横拖顶部三角调整淡化时长。抓住后再按 **⌥**（**Alt**）可绕过吸附，先按键再点击则重置手柄。

3. 纵向拖圆形张力手柄改变曲率。右键可选单曲线或平滑曲线。启用【视图 > 显示淡化预览】查看处理后的波形。

![剪辑增益 → 下沿手柄 · 淡化长度 → 顶部三角 · 交叉淡化 → 重叠区域](./assets/diagram.svg)

4. 右键点击【显示淡化】，为当前工程启用【自动交叉淡化】。将两个音频剪辑在同一行重叠，重叠宽度决定过渡时间。

5. 重叠曲线的张力值相同时手柄联动。若手动淡化阻止自动过渡，可选中两个剪辑，执行【剪辑菜单 > 重置淡化】清除手动形状。
