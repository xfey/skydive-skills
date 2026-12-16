---
name: after-effects-expression-motion-rig
title: "用表达式给徽标加循环摆动、可控抖动和惯性回弹"
description: "分别用 loopOut、滑块控制和入帧速度驱动旋转、位置与缩放。"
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

# 用表达式给徽标加循环摆动、可控抖动和惯性回弹

使用 JavaScript 表达式引擎，保持二维徽标的“位置”属性未分离尺寸。按住 **Option 单击** 属性秒表（Windows **Alt 单击**）输入对应表达式。

1. 选 `图层 > 新建 > 空对象`，命名为 `CTRL`。在 **效果和预设** 中搜索并添加 **滑块控制**。选中效果，按 **Return**（Windows **Enter**）改名为 `Shake`，将 **滑块** 设为 **12**。
2. 在徽标的 **位置（P）** 输入 `wiggle(3,thisComp.layer("CTRL").effect("Shake")(1))`。用序号读取第一个控件，中英文界面都能用。把 Shake 动画到 **0** 即可停止抖动。
3. 在 **旋转（R）** 上间隔半秒设置 **−8°** 和 **+8°** 两个关键帧，按 **F9** 缓动。为旋转输入 `loopOut("pingpong")`，到达末帧后沿原路往返。

![滑块控制位置抖动，旋转独立往返循环](./assets/controls.svg)

4. 让 **缩放（S）** 在 **6 帧** 内从 **70%** 增到 **100%**，保留末帧前的线性插值。为缩放输入以下表达式，让徽标越过目标后逐渐回稳。

```js
const k = key(numKeys).time;
const t = time - k;
const v = velocityAtTime(k - 0.001);
t < 0 ? value : value + v * 0.04 * Math.sin(18*t) * Math.exp(-6*t);
```

5. 调大 **0.04** 增加回弹幅度，调大 **6** 加快衰减。若末帧缓入到速度接近零，回弹也会很弱。

![缩放越过目标值后振幅逐次减小](./assets/spring.svg)
