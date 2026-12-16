---
name: fl-studio-wave-candy
title: "Wave Candy 电平与立体声分析"
description: "跟随所选插入轨，读取波形、频谱、峰值与立体声图形。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Wave Candy", "频谱", "矢量示波器"]
sources:
  - title: "Image-Line · Wave Candy - Visual Effect"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Wave%20Candy.htm"
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
---

# Wave Candy 电平与立体声分析

1. 在【混音器（**F9**） > 当前轨道（C）】加载 Wave Candy 跟随所选混音器轨道，或放在固定槽位观察效果链中的某一点。

2. 选择示波器观察振幅随时间的变化。调整时间窗以分开瞬态或显示单个周期。HOLD 冻结画面以便读数。

3. 频谱视图中频率从下到上增加，颜色代表强度。持续的水平频带与短促的宽频起音呈现不同形状。

![示波器 → 振幅随时间变化 · 峰值表 → 左声道与右声道 · 矢量示波器 → 单声道与宽声场](./assets/diagram.svg)

4. 切换到电平表，选 Peak 读取左右峰值。保持时间决定峰值标记停留多久，衰减速度决定柱条回落速度。

5. 矢量示波器中居中单声道形成垂直线，偏左或偏右会倾斜。横向展开表示声道差异较大，可用混音器合并单声道试听。
