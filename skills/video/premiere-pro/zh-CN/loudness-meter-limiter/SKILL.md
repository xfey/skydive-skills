---
name: premiere-pro-loudness-meter-limiter
title: "响度计与强制限幅：综合响度和实际峰值"
description: "在限幅后测量综合响度，按目标差值调整增益并独立检查实际峰值。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["LUFS", "强制限幅", "响度计", "实际峰值", "母带"]
sources:
  - title: "在 Premiere 中应用音频效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "将响度计应用于 Premiere Pro 中的轨道 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/apply-loudness-meter-to-a-track.html"
  - title: "在 Premiere 中测量轨道响度 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/measure-the-loudness-of-your-track.html"
  - title: "在 Premiere 中编辑响度计设置 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/edit-loudness-meter-settings.html"
---

# 响度计与强制限幅：综合响度和实际峰值

综合响度用 LUFS 衡量整段节目的响度，最大实际峰值用 dBTP 表示重建波形的峰值。图中分别以 −14 LUFS 和 −1 dBTP 为例。

1. 按 **Shift+6** 打开**音轨混合器**。**混合**推子保持 **0 dB**，展开**显示/隐藏效果和发送**，在总轨插入**振幅和压缩 > 强制限幅**。

2. 双击限幅器，先设**最大振幅 −2 dB、输入增强 0 dB**。下一个槽插入**特殊 > 响度计**，测限幅之后的信号。

![限幅后测量](./assets/chain.svg)

3. 在响度计**设置**选 **LUFS**，设**目标响度 −14、最大实际峰值 −1**。这些值只设参考线。重置响度计，关闭循环，从头到尾播放一次。

4. 增益估算值为目标响度减去实测**综合**响度。从 −17 调到 −14 LUFS 可试**输入增强 +3 dB**。限幅会减小实际增幅，重置后重播全段。

5. 最大实际峰值超标时降低限幅上限再测。限幅过重可能产生抽吸感。有损编码可能引入新峰值，需另测编码文件。

![综合响度与实际峰值分别测量](./assets/measure.svg)
