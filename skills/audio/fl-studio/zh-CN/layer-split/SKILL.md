---
name: fl-studio-layer-split
title: "Layer 子通道与按通道拆分样式"
description: "将一份乐谱分发给多个乐器，或把已有声部分拆成独立样式。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Layer", "设置子通道", "按通道拆分"]
sources:
  - title: "Image-Line · Channel Settings - Layer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_layer.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
---

# Layer 子通道与按通道拆分样式

1. 选择【添加 > Layer】。保持面板开启，在通道机架（**F6**）右键点选所需子通道的选择灯，回到 Layer 点击【设置子通道】。

2. 点击【显示子通道】查看成员。在 Layer 的钢琴卷帘输入音符即可驱动这些通道。直接写在子通道的音符绕过 Layer 电平调整。

3. 开启 Random 后每个音符随机触发一个子通道。开启 Crossfade 并转动 Fade 可混合相邻子通道。各子乐器保留原混音器输出。

![Layer → 一份乐谱，多路发声 · 随机 → 每音选一个子通道 · 按通道拆分 → 各自生成样式](./assets/diagram.svg)

4. 【拆分子通道】从 Layer 根键开始为各子通道逐一分配琴键，并调整子通道根键以保持播放音高。

5. 对于已有声部，选择【样式 > 按通道拆分】。每个活跃通道的乐谱生成一个具名样式。仅由 Layer 触发的空白子通道没有独立音符可拆。

6. 要重新合并，将拆出的样式剪辑上下对齐至同一起点，选中后执行【播放列表菜单 > 编辑 > 合并所选剪辑】。
