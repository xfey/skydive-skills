---
name: audition-pitch-correction
title: "频谱音高显示与手动音高更正"
description: "跟踪基频，绘制局部音高偏移，或将单音素材校正到指定音阶。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["手动音调校正", "自动音调校正", "频谱音调显示"]
sources:
  - title: "在使用波形编辑器时应用手动音调校正效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/manual-pitch-correction-effect.html"
  - title: "时间与变调操作效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/time-pitch-manipulation-effects.html"
---

# 频谱音高显示与手动音高更正

频谱音调显示中亮蓝线是基频，黄红色表示泛音，亮绿线是校正后的音高。

1. 在波形选项栏点**频谱音调显示**。右键拖动纵向标尺放大，在**频谱显示 > 音调显示**设置网格线。

2. 选择`效果 > 时间与音调 > 手动音调更正`。在**手动音调校正**中选音调最清楚的**参考声道**。所有声道应用相同校正。

![频谱音调 · 基频与泛音 · 手动音调校正 · 黄色包络 · 校正后音高 · 绿色曲线](./assets/diagram.svg)

3. 拖**调整音调**统一偏移，或在波形的黄色包络上加关键帧。单音两侧加零偏移点，开启**样条曲线**平滑过渡。

4. 语音的**音调曲线分辨率**可试 2048 或 4096。点**应用**写入手动校正。**自动音调校正**也能在多轨效果组实时工作。

5. 自动模式选音阶与调性，或选**半音**就近校正。**敏感度** 50 音分只校正距目标半个半音以内的音。较慢**起奏**保留颤音。
