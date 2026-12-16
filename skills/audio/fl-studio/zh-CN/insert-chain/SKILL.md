---
name: fl-studio-insert-chain
title: "插入顺序、轨道均衡与立体声宽度"
description: "追踪十个串联效果槽，调整各槽混合量并收窄立体声。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["效果槽", "轨道均衡", "立体声分离"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Effects Slots"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_plugin.htm"
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
---

# 插入顺序、轨道均衡与立体声宽度

1. 在混音器（**F9**）选中插入轨，点击空效果槽 >【选择】。音频沿第 1 至 10 槽向下流动。放在均衡器之后的压缩器会响应均衡后的频谱。

2. 选择【效果槽菜单 > 上移】或【下移】更改顺序。效果列表可滚动时可按 **⇧** 滚动滚轮。点击启用灯旁通，或用混合电平旋钮调节处理信号与该槽输入信号的比例。

3. 内置三段轨道均衡器位于效果之后。先调低、中、高频增益，再用对应控件调整频率与带宽。

![效果槽 1–10 → 依次处理 · 轨道均衡 → 三个频段 · 合并 → 单声道求和](./assets/diagram.svg)

4. 立体声分离旋钮向右合并到单声道，向左强调左右声道差异。中点保留输入宽度。

5. 推子设置效果后的电平。要改变进入第 1 槽的信号强度，可调节源通道音量或发送轨电平。
