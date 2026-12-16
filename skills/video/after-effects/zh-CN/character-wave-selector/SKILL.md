---
name: after-effects-character-wave-selector
title: "表达式选择器：字符索引与相位差"
description: "用 textIndex 与 textTotal 在可编辑文本上分配各字符的动画相位。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["表达式选择器", "textIndex", "波浪文字", "逐字动画"]
sources:
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# 表达式选择器：字符索引与相位差

**表达式选择器 > 数量** 对每个字符分别求值。`textIndex` 从 1 开始，`textTotal` 表示当前计数方式下的文本单位总数。

1. 在单行点文本里选 `文本 > 动画 > 位置`，把动画制作器的位置设为 **0, −24**，保持图层位置不变。

2. 在同一动画制作器选 `添加 > 选择器 > 表达式`，删除 **范围选择器 1**，只留表达式选择器。

![每六字一个波长、0.00 秒、0.25 秒、0.50 秒](./assets/diagram.svg)

3. 展开 **表达式选择器 1 > 数量**。把默认表达式换成 `100*Math.sin(2*Math.PI*((time-inPoint)-(textIndex-1)/6))`。

4. 数量在 **−100% 到 100%** 之间变化。0.25 秒时首字上升 24 像素。把 **6** 换为 `textTotal`，整行就只占一个波长。

5. 用 `(time-inPoint)*2` 替换 `time-inPoint` 即可加倍速度。收尾时用 8 帧把动画制作器位置从 **0, −24** 变为 **0, 0**。
