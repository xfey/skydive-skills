---
name: davinci-resolve-dialogue-eq-de-ess
title: "Fairlight 轨道均衡器与窄带去齿音"
description: "用窄带扫频找到房间共振，再用 Fairlight FX 去齿音插件处理刺耳的嘶声。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fairlight, 对白均衡, 去齿音, 共振]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 17 Fairlight 音频指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-17-Fairlight-Audio-Post.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 181 · Fairlight FX"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "影视飓风 · 达芬奇音频教程，均衡器"
    url: "https://www.youtube.com/watch?v=ABMOxmjreGI"
---

# Fairlight 轨道均衡器与窄带去齿音

轨道均衡器持续改变整轨频谱。片段去齿音器在齿音触发时衰减选定频段。钟形滤波器的 Q 值越高，带宽越窄。

1. 按 **Shift+7** 到 `Fairlight`，循环播放同时有元音和齿音的一句。双击 `调音台` 轨道的均衡器图，将 `频段1` 设为高通，从 **70 Hz** 试起。元音变薄时降低截止频率。
2. 将 `频段3` 设为钟形，**Q 值 5**，临时提升 **6 dB**，在 **200–500 Hz** 扫听箱体共鸣。找到最明显的频点后改为 **衰减 2–4 dB**，与旁路均衡器时比较。

![先提升扫频，再对共振频点做小幅衰减](./assets/eq.svg)

3. 从 `特效 > Fairlight FX` 把 `De-Esser`（去齿音）拖到片段。选窄带，开启 `Listen to Ess Only`（只听齿音），在 **5–8 kHz** 扫动目标频率，直到移除的声音以嘶声为主。
4. 关闭单听。反应时间从中等开始，逐渐增加处理量直到刺耳的尖峰变柔。辅音含混、口齿不清时减小处理量并收窄范围。

![窄带衰减集中在短促的齿音段](./assets/ess.svg)
