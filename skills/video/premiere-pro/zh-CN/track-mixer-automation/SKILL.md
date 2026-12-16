---
name: premiere-pro-track-mixer-automation
title: "音轨混合器：读取、写入、触摸与保持"
description: "控制轨道自动化何时开始写入，以及松开推子后如何处理已有曲线。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音轨混合器", "自动化", "触摸", "保持", "写入"]
sources:
  - title: "Premiere 中音轨混音器自动化模式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/audio-track-mixer-automation-modes.html"
  - title: "在 Premiere 中调整音轨音量"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-track-volume.html"
  - title: "在 Adobe Premiere 中将音频效果设置为推子前或推子后"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/designate-a-track-effect-as-pre-fade-or-post-fade.html"
  - title: "在 Premiere 中为音频片段混合器设置自动化模式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/set-automation-modes-for-audio-clip-mixer.html"
---

# 音轨混合器：读取、写入、触摸与保持

轨道自动化在播放时随播放头写入。移动剪辑时，关键帧保留在轨道上。

1. 按 **Shift+6** 打开**窗口 > 音轨混合器**。在目标通道条顶部选自动化模式。**关闭**忽略曲线，**读取**跟随已有曲线。

2. **写入**从开始播放就记录启用的参数，即使尚未移动推子。经过的区间可能覆盖原有数值。

3. **触摸**先读取，移动控件才写入，松开后回到原曲线。**自动匹配时间**控制返回用时。

![松开推子后的电平](./assets/controls.svg)

4. **保持**也在移动控件后开始写入，松开后继续写最后的值，直到停播。切回**读取**回放。

5. 拉高轨道，在**显示关键帧 > 轨道关键帧 > 音量**编辑结果。若要让自动化随剪辑移动，按 **Shift+9** 打开**音频剪辑混合器**，启用关键帧写入，在面板菜单选择触摸或保持关键帧模式。
