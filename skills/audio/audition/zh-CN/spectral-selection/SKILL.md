---
name: audition-spectral-selection
title: "频谱选区与谐波选择"
description: "隔离窄频带、追踪音高变化，用画笔不透明度控制选区权重。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["选框", "套索", "画笔选择", "自动选择"]
sources:
  - title: "在 Adobe Audition 中选择音频和音频范围 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/selecting-audio.html"
  - title: "使用 Adobe Audition 在波形编辑器中显示音频 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/displaying-audio-waveform-editor.html"
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# 频谱选区与谐波选择

频谱选区同时限制处理时间与频率，其他频带可保留原音。

1. 在波形中按 **⇧D**（Shift+D）打开**频谱频率显示**。用**选框选择**圈出矩形，拖动边缘缩窄频带。

2. 用**套索选择**沿弯曲线条圈选。使用套索或画笔时按住 **Shift** 拖动可添加，按住 **Option**（Alt）拖动可减去。

![选框 · 时间 × 频率 · 套索 · 沿轮廓圈选 · 谐波 · 220 · 440 · 660 Hz](./assets/diagram.svg)

3. 将**画笔选择**的大小调至与线条同宽。降低**不透明度**可局部减弱效果，重复涂抹会增加权重。

4. 在线性标尺上选中基频，按住 Shift 拖动补选整数倍频。基频为 220 Hz 时，接下来两条谐波在 440 和 660 Hz。扣除无关的交叉成分。

5. 在**频谱显示**设置中启用**当存在频谱选区时仅播放选定的频率**，试听选区。降低选区增益后取消选择，听完整频带。

6. 要自动处理稳定的谐波序列，先选定时间范围，再打开`效果 > 降噪/恢复 > 消除嗡嗡声`。将**频率**设为基频，用**谐波数**覆盖对应谱峰。此操作直接滤除谐波，不会生成频谱选区。
