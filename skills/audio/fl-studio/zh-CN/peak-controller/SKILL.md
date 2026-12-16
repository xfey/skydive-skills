---
name: fl-studio-peak-controller
title: "Fruity Peak Controller 峰值调制"
description: "用双极性深度、衰减与可选 LFO 将音频峰值转换为参数变化。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Peak Controller", "峰值跟随", "衰减"]
sources:
  - title: "Image-Line · Fruity Peak Controller - Effect Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Peak%20Controller.htm"
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
---

# Fruity Peak Controller 峰值调制

1. 在混音器（**F9**）的触发轨插入 Fruity Peak Controller。若要用处理后的峰值驱动调制，将它放在相关效果之后。

2. 右键点击目标旋钮 >【链接到控制器 > 内部控制器 > Peak ctrl - Peak】并接受。改选 Peak+LFO 可叠加周期运动。

3. BASE 设定静止位置，VOL 范围为 −200% 到 +200%。较高 BASE 配合负 VOL 可在源信号增强时压低目标。

![音频峰值 → 电平检测 · 正向 VOL → 起音时上升 · 负向 VOL → 起音时下降](./assets/diagram.svg)

4. DECAY 控制回到 BASE 的时间，调高可衔接密集峰值。TENSION 改变起音与回落曲线。

5. 关闭 Mute 可让触发信号继续发声。开启后该槽下游静音，峰值输出仍持续控制目标。
