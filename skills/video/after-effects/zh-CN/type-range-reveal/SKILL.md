---
name: after-effects-type-range-reveal
title: "范围选择器：逐字显隐与平滑度"
description: "用选区边界控制文字显隐，通过平滑度切换逐字硬切与渐变。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["范围选择器", "打字机", "文字动画", "逐字出现"]
sources:
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "School of Motion • Tutorial: Animating Type with Text Animators in After Effects"
    url: "https://schoolofmotion.com/blog/text-animators-after-effects"
---

# 范围选择器：逐字显隐与平滑度

动画制作器只影响选中的字符。增大 **开始** 时，字符依次离开选区，恢复原有状态。

1. 在时间轴展开文本图层，选 `文本 > 动画 > 不透明度`。把 **动画制作器 1** 内的 **不透明度** 设为 **0%**，图层自身保持 100%。

2. 展开 **范围选择器 1**，保持 **结束 100%、偏移 0%**。在显现区间将 **开始** 从 **0%** 动画到 **100%**，反向设置即可隐藏字符。

![开始 • 选中的字符保持隐藏、0%、50%、100%](./assets/diagram.svg)

3. 在 **高级** 中将 **形状** 设为 **正方形**，**平滑度** 设为 **0%**。用线性关键帧保持匀速打字。

4. 把 **依据** 改成 **不包含空格的字符**，跳过空格造成的停顿。用空格分词的文案还可按 **词** 显示。

5. 柔和入场时，在同一动画制作器中选 `添加 > 属性 > 位置`，设为 **0, 32**，恢复 **平滑度 100%**。字符离开选区时就会边上移边显现。
