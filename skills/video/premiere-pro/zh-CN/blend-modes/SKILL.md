---
name: premiere-pro-blend-modes
title: "不透明度混合模式：相乘、滤色、叠加与差值"
description: "根据中性色和通道值判断两层画面的混合结果。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["混合模式", "不透明度", "相乘", "滤色", "差值"]
sources:
  - title: "在 Premiere 中使用混合模式组合视频"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-composites/combine-multiple-videos-or-stil-images-using-blend-modes.html"
  - title: "Premiere 中的混合模式选项"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-composites/blend-mode-options.html"
---

# 不透明度混合模式：相乘、滤色、叠加与差值

上层提供源色 S，下方合成结果提供基色 B。以下以 0 到 1 的不透明通道值说明。

1. 上下轨道在时间上重叠，选上层按 **Shift+5** 打开**效果控件 > 不透明度 > 混合模式**。**正常**在完全不透明时显示上层。

2. **相乘**计算 B × S，白色保留基色，黑色得到黑色。**滤色**计算 1 − (1 − B)(1 − S)，黑色保留基色。

3. **叠加**根据基色通道值压暗或提亮，源色为 50% 灰时结果不变。**柔光**的对比度变化较弱。

![两个 50% 灰通道完全不透明时的结果](./assets/controls.svg)

4. **差值**取两通道差的绝对值。两帧完全相同且不透明时呈黑色，残留边缘可用于对齐画面。

5. 降低**不透明度**使混合结果趋近基色。启用秒表即可保持模式不变、单独动画化混合强度。
