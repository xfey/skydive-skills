---
name: fl-studio-tempo-fit
title: "检测速度、匹配速度与拉伸"
description: "选择要改变的速度，在裁剪和拉伸之间切换剪辑边缘行为。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["匹配速度", "检测速度", "拉伸", "BPM"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Sampler Channel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_sampler.htm"
---

# 检测速度、匹配速度与拉伸

1. 在播放列表（**F5**）打开音频剪辑左上菜单 >【检测速度】。选择合理的 BPM 范围。需要工程跟随采样时再接受建议的工程速度。

2. 要让采样跟随工程则选【匹配速度】。输入已知的原始 BPM 或选测速范围。若测得速度减半，推算的每拍时长就会加倍。

3. 双击剪辑 >【时间拉伸 > 模式】。选择拉伸在变速时保持音高，选择重采样使音高随速度变化。

![原始 → 源时长 · 裁剪 → 速度不变 · 拉伸 → 对齐小节](./assets/diagram.svg)

4. 切到音频剪辑焦点，按 **⇧M** 启用拉伸。把边缘拖到小节线可缩放内容。关闭后拖边缘按当前速度裁剪或展开。

5. 时间设置属于通道。若只拉伸一个实例，先选择【设为唯一】。右键点击 TIME 可精确指定拍长。
