---
name: premiere-pro-audio-gain-volume
title: "音频增益与音量：峰值标准化、剪辑与轨道关键帧"
description: "设置输入增益，整组或逐剪辑标准化峰值，指定音量变化写入层级。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音频增益", "峰值标准化", "剪辑音量", "轨道音量", "关键帧"]
sources:
  - title: "在 Premiere 中调整音频增益"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-gain-in-audio.html"
  - title: "在 Premiere 中调整音轨音量"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-track-volume.html"
  - title: "Premiere 键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 音频增益与音量：峰值标准化、剪辑与轨道关键帧

增益改变剪辑输入电平，剪辑音量随剪辑移动，轨道音量固定在序列时间上。

1. 选时间轴音频，按 **G** 打开**剪辑 > 音频选项 > 音频增益**。查看**峰值振幅**。**设置增益为**指定绝对值，**调整增益量**叠加相对分贝数。

2. **将最大峰值标准化为**给选区统一增益。若峰值为 −9 和 −15 dB，目标为 −3 dB，两段均提高 6 dB。

3. **将所有峰值标准化为**独立调整每段。上例分别提高 6 和 12 dB。峰值相同的剪辑仍可能有不同综合响度。

![标准化到 −3 dB 后的峰值](./assets/controls.svg)

4. 拉高音轨，选**显示关键帧 > 剪辑关键帧 > 音量 > 电平**。按住 **Cmd**（Windows **Ctrl**）单击音量线加点，上下改电平，左右改时间。

5. 切到**轨道关键帧 > 音量**编辑序列级包络。用四点在两段斜坡之间限定音量变化区间。峰值标准化保留这些包络。
