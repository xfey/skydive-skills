---
name: audition-dynamics-curve
title: "动态处理的传输曲线与噪声门"
description: "读懂输入与输出电平曲线，设置扩展、压缩与限幅。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["动态处理", "动态", "自动门限", "扩展器"]
sources:
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
---

# 动态处理的传输曲线与噪声门

传输图横轴是输入分贝，纵轴是输出分贝。沿对角线时电平不变。

1. 打开`效果 > 振幅与压缩 > 动态处理`。在**动态**选项卡重置图形，在需要改变响应的电平添加控制点。

2. 在输入与输出均为 −20 dB 处设点。将 0 dB 输入对应的输出改为 −15 dB。输入增加 20 dB，输出增加 5 dB，即 **4∶1** 压缩。

![扩展 · 阈值以下斜率变陡 · 压缩 · 输入增 4 dB → 输出增 1 dB · 限幅 · 水平上限](./assets/diagram.svg)

3. 将低电平段拉至对角线以下做向下扩展。急剧下落形成门控，高电平段拉平则限幅。

4. 在**设置**中选**峰值模式**捕捉快速峰值，或用 **RMS 模式**响应平均电平。分别设置**电平检测器**与**增益处理器**的起奏和释放。

5. **样条曲线**平滑转折。需要分模块开关时，改用独立的**动态**效果，分别控制**自动门限**、**压缩器**、**扩展器**与**限制器**。
