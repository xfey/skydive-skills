---
name: fl-studio-convolver
title: "Fruity Convolver 脉冲响应塑形"
description: "在插入轨或返回轨编辑脉冲衰减、均衡与湿声比例。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Convolver", "脉冲响应", "混响"]
sources:
  - title: "Image-Line · Fruity Convolver Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Convolver.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Fruity Convolver 脉冲响应塑形

1. 选择【混音器（**F9**） > 效果槽 > Fruity Convolver】。点击浏览脉冲，将脉冲文件从浏览器拖入脉冲编辑器。

2. 启用 Normalize 让不同响应的响度更接近。专用返回轨上将 Dry 设为零，用 Wet 调节处理后的电平。

3. 在脉冲编辑器选择音量包络。右键点击加点，将尾部节点向下拖可减少后期反射。

![脉冲响应 → 空间衰减 · 音量包络 → 缩短尾部 · 湿声返回 → 塑形后响应](./assets/diagram.svg)

4. 打开脉冲均衡器，绘制曲线并调高 EQ 以混入均衡后的脉冲。衰减低频可减少余音中低频堆积。

5. 输入立体声分离在卷积前生效，湿声立体声分离只改变处理结果的宽度。右转趋向单声道，左转增加分离度。
