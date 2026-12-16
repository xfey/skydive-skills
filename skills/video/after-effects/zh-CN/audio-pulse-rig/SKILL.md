---
name: after-effects-audio-pulse-rig
title: "音频振幅：关键帧转换与表达式映射"
description: "读取声道滑块，平滑振幅峰值，把信号区间映射到图层属性。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["将音频转换为关键帧", "双声道", "音频振幅", "卡点"]
sources:
  - title: "After Effects 中分类的动画工具"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/assorted-animation-tools/assorted-animation-tools.html"
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# 音频振幅：关键帧转换与表达式映射

关键帧助手测量工作区域内可听音源的振幅。它按信号强度变化，做节拍联动时可单独启用节奏声部。

1. 关闭其他图层的音频，用 **B、N** 设工作区域。选 `动画 > 关键帧助手 > 将音频转换为关键帧`。生成后恢复原来的混音。

2. 将生成的 **音频振幅** 层命名为 `Beat`。按 **U**，观察安静帧与重拍帧的 **双声道 > 滑块** 读数。把双声道效果改名 `Level`。

![振幅映射到缩放、弱音 ≤ 4、峰值 18、上限 115%](./assets/diagram.svg)

3. 选目标层按 **S**，按住 **Option**（Windows **Alt**）单击缩放秒表，输入 `const a=thisComp.layer("Beat").effect("Level")(1).smooth(0.06,5); value*linear(a,4,18,1,1.15)`。

4. `smooth(0.06,5)` 在 0.06 秒内取 5 个样本求平均。`linear` 将振幅 **4–18** 映射为 **1–1.15** 倍，区间外保持端值。用实测底噪与峰值替换输入上下限。

5. 缩短 **0.06 秒** 平滑窗口可让起音更利落。转换生成的是固定关键帧，改了音频时间后重新转换并恢复两个名称。
