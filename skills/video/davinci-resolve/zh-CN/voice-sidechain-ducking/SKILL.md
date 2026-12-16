---
name: davinci-resolve-voice-sidechain-ducking
title: "Fairlight 侧链闪避与 −14 LUFS 整体响度"
description: "采集底噪，用对白触发音乐压缩，再用 Fairlight 响度计测量整段节目。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fairlight, 侧链压缩, 降噪, 响度, 音乐闪避]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 17 Fairlight 音频指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-17-Fairlight-Audio-Post.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Fairlight Audio Post（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fairlight-Audio-Post.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 177, 182 · Dynamics and Audio Meters"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Jason Yadlovski · 新版侧链压缩"
    url: "https://www.youtube.com/watch?v=y2Vnp_XyRI4"
---

# Fairlight 侧链闪避与 −14 LUFS 整体响度

**A1** 对白触发 **A2** 音乐压缩器的检测电路，增益衰减仅作用于 A2。网络交付目标示例为 **整体响度 −14 LUFS、真峰值 ≤ −1 dBTP**。

1. 按 **Shift+7** 到 `Fairlight`。从 `特效 > Fairlight FX` 将 `Noise Reduction`（降噪）拖到对白片段。选 `手动`，点 `采集`，只播放底噪，在人声开始前再点一次结束采集。
2. 在 `调音台` 双击 A2 的 `动态` 图，开启 `压缩器`。在 `侧链` 中将来源（Source）选为 A1 并开启（On）。短暂打开监听（Listen）确认检测信号是对白，再关闭。

![A1 触发 A2 压缩器，两轨音频均送至混音总线](./assets/route.svg)

3. 先试压缩比 **4:1**，启动 **10 ms**、保持 **120 ms**、释放 **350 ms**。降低阈值，让讲话时音乐衰减 **4–8 dB**。字间音乐忽大忽小时延长保持时间。
4. 在主混音 `响度计` 菜单选 `BS.1770-4` 和 `绝对比例`。点 `重置`、`开始`，从头到尾播放一次，读取 `整体响度` 和 `真峰值`。
5. 若测得 **−16 LUFS / −4 dBTP**，主总线推高 **2 dB**，重置并复测。若加增益会超出真峰值上限，先压低最响的瞬态。

![保持时间跨过字间停顿，句末音乐逐渐恢复](./assets/duck.svg)
