---
name: audition-compressors
title: "单频段、多频段与电子管建模压缩"
description: "让全频信号联动衰减，或只压缩四个频段中的指定频段。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["单频段压缩器", "多频段压缩器", "电子管建模压缩器"]
sources:
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "在 Audition 中使用效果控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/effects-controls.html"
---

# 单频段、多频段与电子管建模压缩

全频检测器可能因低频峰值拉低整段混音。分频能把这种反应限制在对应频带。

1. 在`效果 > 振幅与压缩`选**单频段压缩器**。设置**阈值**和**压缩比**。3∶1 时，超过阈值 9 dB 的部分在补偿前只剩 3 dB。

2. 缩短**起奏**捕捉峰值，延长则保留起音。调**释放**让增益在两次发声间恢复，避免跟随每个低频周期起伏。

![单频段 · 一条增益曲线 · 多频段 · 三个分频点 · 电子管建模 · 压缩与音染](./assets/diagram.svg)

3. 在**多频段压缩器**中拖动三个**分频**边界。用频段**独奏**定位问题，点**旁路**听该频段未经压缩的声音。

4. 调整阈值时看各带**增益降低表**。按住 **⌥⇧**（Alt+Shift）临时链接频段控制，保留相对差值。

5. 需要谐波音染时选**电子管建模压缩器**。用**输出增益**匹配旁路电平，分辨音色与音量的变化。
