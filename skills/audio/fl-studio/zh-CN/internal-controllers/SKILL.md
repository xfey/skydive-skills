---
name: fl-studio-internal-controllers
title: "公式与包络控制器"
description: "用公式组合归一化信号，或用钢琴卷帘音符重复触发调制。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Fruity Formula Controller", "Fruity Envelope Controller", "发音控制器"]
sources:
  - title: "Image-Line · Fruity Formula Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Formula%20Controller.htm"
  - title: "Image-Line · Fruity Envelope Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Envelope%20Controller.htm"
  - title: "Image-Line · Internal Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_internal.htm"
---

# 公式与包络控制器

1. 在混音器（**F9**）效果槽加载 Fruity Formula Controller。输入乘法公式 `a*b`，使用两个小写旋钮变量，按回车编译。

2. 右键点击 a 和 b 分别链接来源。a = 0.8、b = 0.5 时监视值为 0.4。输出超出 0–1 的部分会被截断。

3. 目标选择【链接到控制器 > 内部控制器 > Formula ctrl - Out】。要等比例混合来源，可改为编译 `(a+b)/2`。

![a × b → 公式输出 · 琴键 → 触发音符 · 包络 → 逐音调制](./assets/diagram.svg)

4. 按音符触发时选【添加 > Fruity Envelope Controller】。选择八个发音控制器之一，启用包络并绘制轮廓，在该通道的钢琴卷帘（**F7**）中输入触发音符。

5. 在内部控制器中把目标链接到对应编号。BASE 控制偏移，ENV 控制有方向的深度。若力度或键盘映射也在改变输出，可关闭不用的映射。
