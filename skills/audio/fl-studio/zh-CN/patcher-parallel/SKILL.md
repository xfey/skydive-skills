---
name: fl-studio-patcher-parallel
title: "Patcher 并行效果与干声路径"
description: "把音频分送到独立效果链，与可调干声合并输出。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Patcher", "并行效果", "干湿混合"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Effects Slots"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_plugin.htm"
---

# Patcher 并行效果与干声路径

1. 在混音器（**F9**）效果槽加载 Patcher，打开 Map。左侧 From FL Studio 提供输入音频，右侧 To FL Studio 接收处理结果。

2. 右键点击空白处 >【添加插件】。从输出点拖到输入点连接黄色音频端口。绿色传送音符与事件，红色传送参数值。

3. 从输入到输出保留黄色直通线作为干声。从同一输入再分一路经过效果器，将效果器输出接到 To FL Studio。

![串联 → A 进入 B · 并联 → 干湿合并 · 双效果 → 单路输出](./assets/diagram.svg)

4. 并行效果设为全湿，避免重复干声。纵拖连线中间的箭头，或在支路插入 Fruity Balance 独立调节增益。

5. 串联时将 A 输出接到 B 输入，移除 A 直达输出的旁路。若已在 Patcher 混合干湿声，混音器效果槽混合量保持全开。
