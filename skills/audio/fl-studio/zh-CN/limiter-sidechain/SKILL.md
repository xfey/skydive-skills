---
name: fl-studio-limiter-sidechain
title: "Fruity Limiter 侧链压缩"
description: "按名称选择检测输入，设置压缩深度、拐点和恢复时间。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Limiter", "侧链压缩", "闪避"]
sources:
  - title: "Image-Line · Fruity Limiter - Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Limiter.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Fruity Limiter 侧链压缩

1. 在混音器（**F9**）选中触发轨。右键点击需要被压低的轨道的路由箭头 >【侧链至此轨道】。发送旋钮保持零。

2. 在接收轨插入 Fruity Limiter，点击 COMP。右键点击 SIDECHAIN 按名称选触发轨。数字表示输入连接索引，与混音器轨道号无关。

3. 只有一路外部源时选 1，零使用主输入。降低 THRES 直到触发峰值越过阈值，再将 RATIO 提高到 1:1 以上压低接收轨增益。

![触发信号 → 外部峰值 · 增益 → 压低后恢复 · 软拐点 → 渐进压缩比](./assets/diagram.svg)

4. 硬拐点、4:1 压缩比下，超过阈值 8 dB 时稳定后的目标衰减为 6 dB。调软 KNEE 可让阈值附近逐渐进入压缩。

5. 缩短 ATT 加快压低，延长 REL 放慢恢复。触发结束后观察增益衰减曲线，较长释放可能把相邻峰值之间的衰减连起来。
