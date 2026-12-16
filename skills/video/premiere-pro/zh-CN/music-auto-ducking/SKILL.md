---
name: premiere-pro-music-auto-ducking
title: "基本声音自动闪避：触发条件、淡化与音量关键帧"
description: "根据音频类型生成音乐或环境声闪避关键帧，手动调整音量包络。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基本声音", "自动闪避", "旁白", "音量关键帧"]
sources:
  - title: "在 Premiere 中自动闪避音频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html"
  - title: "在 Premiere 中使用“基本音频”面板编辑音频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/audio-editing-with-essential-sound-panel.html"
  - title: "How to Mix Sound in Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2021/11/12/how-to-mix-sound-for-video-in-premiere-pro"
---

# 基本声音自动闪避：触发条件、淡化与音量关键帧

闪避在背景音频上写入剪辑音量变化。移动触发剪辑可重新生成曲线。

1. 在**窗口 > 基本声音**中标记类型。选**音乐**或**环境声**剪辑，启用**闪避**，在**闪避对象**选触发类型，如**对话**。

2. **敏感度**控制触发条件，**闪避量**设衰减分贝数，**淡化持续时间**设斜坡长度。同为 −12 dB，600 毫秒比 250 毫秒变化更缓。

![开口前完成淡化](./assets/duck.svg)

3. **淡化位置**将斜坡放在触发区间外侧、内侧或跨越边界。开启**自动更新关键帧**可跟随修剪和移动。

4. 手动调整时关闭自动更新，点**生成关键帧**。拉高音轨，在**显示关键帧 > 剪辑关键帧 > 音量 > 电平**查看斜坡。

5. 选中短间隙内回升的高点按 **Delete**，保留两端等高的低点。重新生成会覆盖手动修改。

![跨过换气间隙保持低音量](./assets/breath.svg)
