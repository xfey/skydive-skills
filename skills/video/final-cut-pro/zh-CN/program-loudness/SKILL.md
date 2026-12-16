---
name: final-cut-pro-program-loudness
title: "用 MultiMeter 测量节目响度与真实峰值"
description: "测量完整混音，根据交付目标计算增益修正。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["MultiMeter", "LUFS", "综合响度", "真实峰值"]
sources:
  - title: "Apple · 在复合片段中使用音频角色"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2adbd7173/mac"
  - title: "Apple · 电平和响度控制"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro-logic-effects/lgex1d0722a3/mac"
  - title: "Apple · Limiter"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro-logic-effects/lgex931a007e/mac"
---

# 用 MultiMeter 测量节目响度与真实峰值

LU-I 表示综合响度，LU-S 表示最近三秒的响度。普通峰值表无法替代两者。

1. 测量立体声母版时，把未压缩的混音音频放入匹配的空项目。按 **⌘5** 依次给立体声混音应用“Limiter”和“MultiMeter”。

2. 点按音频检查器的“控制”打开 MultiMeter。“电平”选“真实峰值”。还原指示器，关闭循环，从头至尾连续播放一次。

![目标为 −23 LUFS 的示例，−26 LUFS、增益 +3 dB、Limiter、MultiMeter](./assets/diagram.svg)

3. 目标值减去测得的 LU-I 即所需增益。例如指定 −23 LUFS、实测 −26 LUFS，先在限制前增加 **3 dB**。

4. 用 Limiter 的“增益”修正，按交付规范设定真实峰值输出上限。还原并重播。较强限制会改变综合响度，应按新读数微调。
