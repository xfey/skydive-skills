---
name: premiere-pro-loudness-meter-limiter
title: "用强制限幅和响度计把网络混音调到 −14 LUFS"
description: "在限幅器后测完整节目，按综合响度差值调增益，另查实际峰值。"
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

# 用强制限幅和响度计把网络混音调到 −14 LUFS

本例交付要求为**综合 −14 LUFS、实际峰值 ≤ −1 dBTP**。其他平台按各自规格调整。

1. 按 **Shift+6** 打开**音轨混合器**。**混合**推子保持 **0 dB**，展开**显示/隐藏效果和发送**，在总轨插入**振幅和压缩 > 强制限幅**。
2. 双击限幅器，先设**最大振幅 −2 dB、输入增强 0 dB**。下一个槽插入**特殊 > 响度计**，测限幅之后的信号。

![限幅后测量](./assets/chain.svg)

3. 在响度计**设置**选 **LUFS**，设**目标响度 −14、最大实际峰值 −1**。这些值只设参考线。重置响度计，关闭循环，从头到尾播放一次。
4. 若**综合**为 −17 LUFS，试把输入增强加到 **+3 dB**。重置后重播全片，限幅介入时实际增幅可能小于 3 LU。
5. 单独读取实际峰值最大值。若超过 −1 dBTP，降低限幅上限再测。若鼓点引起抽吸，先在前级压下突峰。编码后再测文件有无峰值超限。

![综合响度与实际峰值分别测量](./assets/measure.svg)
