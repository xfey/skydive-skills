---
name: fl-studio-automation-shapes
title: "自动控制节点、张力与 LFO 模式"
description: "塑造过渡曲线，绘制阶梯调制，用振荡器乘以原包络。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["张力", "保持", "脉冲", "LFO"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# 自动控制节点、张力与 LFO 模式

1. 在播放列表（**F5**）关闭步进，右键点击自动控制剪辑线条添加节点。拖动时按 **⇧** 固定数值，按 **⌘**（**Ctrl**）固定时间，按 **⌥**（**Alt**）绕过吸附。

2. 纵拖中间小手柄改变张力，右键点击手柄重置。右键点击节点可更改进入该点的线段形状。

3. 保持让前值持续到跳变点，平滑让节点渐变衔接。阶梯与平滑阶梯通过张力改变级数。

![保持 → 到点跳变 · 平滑阶梯 → 平滑过渡 · LFO × 斜坡 → 深度递增](./assets/diagram.svg)

4. Pulse 产生方波脉冲，Wave 产生正弦起伏。拖动张力调整重复频率。开启步进可按当前吸附间隔连续绘点。

5. 开启滑动后，横移节点会带动后续所有节点。关闭后其余节点保持原位。关闭步进，右键点击节点 >【删除】可移除该点。

6. 双击剪辑，启用 LFO。SPD 设置速度，TENS 改变波形，LVL 在中点两侧分别设置正负调制深度。启用 Multiply 用原包络缩放振荡。关闭 LFO 可再次显示原包络。
