---
name: after-effects-loop-turbulent-displace
title: "湍流置换：形变尺度与循环演化"
description: "控制扭曲场的幅度与细节，让循环圈数与演化匹配，并独立设置采样帧率。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["湍流置换", "循环演化", "沸腾线条", "手绘抖动"]
sources:
  - title: "在 After Effects 中应用扭曲效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html"
---

# 湍流置换：形变尺度与循环演化

演化改变扭曲图案，**循环演化** 使图案按周期重复。将回到初始状态的关键帧放在输出末帧之后一帧。

1. 给图层或预合成添加 `效果 > 扭曲 > 湍流置换`，在边缘留出向外位移的空间。

2. **数量** 控制强度，**大小** 决定扭曲区域尺度，**复杂度** 增加细节。1080p 的轻微形变可分别从 **3–10、20–60、1–2** 起调。

![演化 • 循环 1 圈、0°、180°、360° = 0°](./assets/diagram.svg)

3. 展开 **演化选项**，开启 **循环演化**，把 **循环** 设为 **1** 圈。保持随机种子和 **偏移（湍流）** 不变。

4. 例如制作 **24 帧/秒** 的两秒循环，在较长合成中给 **演化** 设线性关键帧，第 0 帧 **0 圈**，第 48 帧 **1 圈**。总转数应为循环圈数的整数倍。

5. 要做抽帧抖边，按住 **Option**（Windows **Alt**）单击演化秒表，输入 `posterizeTime(8); value`。在第 0 帧按 **B**、第 47 帧按 **N**，渲染工作区域。
