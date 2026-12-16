---
name: audition-match-loudness
title: "批量匹配响度与真峰值限制"
description: "扫描多个文件，指定综合响度目标，在标准化时限制真峰值。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["匹配响度", "ITU-R BS.1770-3", "EBU R128", "LUFS"]
sources:
  - title: "调整响度以在文件之间进行匹配 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "在 Audition 中匹配、淡化和混合剪辑的音量 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/clip-volume-matching-fading-mixing.html"
  - title: "如何在 Audition 中使用特殊效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/special-effects.html"
---

# 批量匹配响度与真峰值限制

目标响度描述节目整体电平，另一项上限约束重建峰值。两者共同决定能提升多少增益。

1. 把文件拖入`窗口 > 匹配响度`，点**扫描**。展开**匹配响度设置**，选择**匹配到**。

2. **ITU-R BS.1770-3** 规定测量方法。按交付规范设目标和容差。**EBU R128** 通常以 −23 LUFS 为目标，−27 LUFS 的文件在限幅前约需增加 4 dB。

![扫描 · 综合响度 LUFS · EBU R128 · 目标 −23 LUFS · 真峰值限制器 · 示例 −1 dBTP](./assets/diagram.svg)

3. **感知响度**按听觉敏感度对频率加权。**峰值音量**对齐最高峰，平均响度仍可能不同。多轨中可通过`剪辑 > 匹配剪辑音量`选择这两种方式。

4. 启用**实际峰值限制**，以 dBTP 设**最高实际峰值级别**。−3 dBTP 的峰值增加 4 dB 后会超出 −1 dBTP 上限 2 dB。

5. 要生成独立文件先设置导出，再点**运行**。限幅会改变综合响度，重新扫描输出并与容差比较。
