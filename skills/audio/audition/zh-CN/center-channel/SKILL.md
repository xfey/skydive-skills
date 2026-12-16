---
name: audition-center-channel
title: "中置声道提取器的分离与渗透"
description: "依据位置、频率范围和相位相似度分离或衰减立体声共有成分。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["中置声道提取", "立体声声像", "相位区分"]
sources:
  - title: "立体声声像效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/stereo-imagery-effects.html"
  - title: "使用 Audition 分析相位、频率和振幅 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
---

# 中置声道提取器的分离与渗透

同样居中的低音和打击乐也可能被提取。立体声反射则可能留在两侧。

1. 在立体声音频上打开`效果 > 立体声声像 > 中置声道提取`。**提取**选**中置**，或用**自定义**指定相位、声像和延迟。

2. 用**频率范围**选择语音或贝斯频带，也可自定上下限，让其他频率通过。

![立体声输入 · 左与右 · 中置 · 共有成分 · 侧边 · 剩余声像](./assets/diagram.svg)

3. 降低**中置声道电平**可削弱共有成分。要单独提取，则保留中置并降低**侧边声道电平**。

4. 在**鉴别**中右移**分频渗透**增强分离，左移使混合更自然。**相位区分**可试 2 至 7。

5. 在**高级**中试用 4096–8192 的 **FFT 大小**。增加**重叠**能平滑过渡，也可能模糊起音并延长处理时间。
