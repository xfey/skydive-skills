---
name: after-effects-expression-motion-rig
title: "运动表达式：随机抖动、关键帧循环与惯性衰减"
description: "控制随机振幅，重复关键帧动画，根据传入速度计算衰减回弹。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [表达式, 滑块控制, wiggle, loopOut, 惯性回弹, velocityAtTime]
sources:
  - title: "使用表达式控件"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-controls/expression-controls.html"
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
  - title: "School of Motion • How to Use the Loop Expression in After Effects"
    url: "https://schoolofmotion.com/blog/loop-expression-after-effects"
  - title: "School of Motion • How to Use the Wiggle Expression in After Effects"
    url: "https://schoolofmotion.com/blog/wiggle-expression"
---

# 运动表达式：随机抖动、关键帧循环与惯性衰减

按住 **Option**（Windows **Alt**）单击属性秒表输入表达式。JavaScript 引擎中的 `value` 返回应用表达式前的属性值。

1. 选 `图层 > 新建 > 空对象`，命名为 `CTRL`。添加 `效果 > 表达式控制 > 滑块控制`。选中效果按 **Return**（Windows **Enter**）改名为 `Shake`。
2. 在 **位置（P）** 输入 `wiggle(3,thisComp.layer("CTRL").effect("Shake")(1))`。首个参数是每秒变化次数，按索引读取的滑块值控制像素振幅，切换界面语言不影响引用。可试 **0–20 像素**。
3. 在 **旋转（R）** 上至少设置两个关键帧。`loopOut("pingpong")` 在末帧后往返播放，`loopOut("cycle")` 从首帧重新开始。循环首尾值相同可避免跳变。

![滑块控制位置抖动，旋转独立往返循环](./assets/controls.svg)

4. 在 **缩放（S）** 上用至少两个关键帧做衰减回弹，末段保持线性插值。采样末个关键帧前一瞬的速度，决定回弹方向和幅度。

```js
const k = key(numKeys).time;
const t = time - k;
const v = velocityAtTime(k - 0.001);
t < 0 ? value : value + v * 0.04 * Math.sin(18*t) * Math.exp(-6*t);
```

5. **0.04** 控制速度对振幅的影响，**18** 是角频率（弧度/秒），**6** 控制衰减速度。若传入速度缓动到零，回弹幅度也会减小。

![缩放越过目标值后振幅逐次减小](./assets/spring.svg)
