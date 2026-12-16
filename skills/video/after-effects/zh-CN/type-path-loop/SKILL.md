---
name: after-effects-type-path-loop
title: "路径文字：对齐、边距与方向"
description: "用蒙版路径排列文字，调整字符朝向并用首字边距控制行进距离。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["路径文字", "首字边距", "环形排版", "循环"]
sources:
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "在 After Effects 中制作文本动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animating-text/text-animation-examples/examples-resources-text-animation.html"
---

# 路径文字：对齐、边距与方向

路径选项读取文本层自身的蒙版。段落对齐方式决定用哪个边距控制文字位置。

1. 选中点文本层，用 **钢笔工具（G）** 或形状工具绘制开放或闭合蒙版，模式设为 **无**。在 `窗口 > 段落` 选左对齐以使用 **首字边距**。

2. 在 `文本 > 路径选项 > 路径` 指定蒙版。**垂直于路径** 让字符随切线转向。**强制对齐** 将字符分布在首尾边距之间。

![首字边距、0 像素、314 像素、628 像素](./assets/diagram.svg)

3. **反转路径** 改变排字方向。在 `窗口 > 字符` 调 **基线偏移** 可改变文字与路径的垂直距离，无需修改路径。

4. 关闭 **强制对齐** 后，左对齐时改变 **首字边距**，右对齐时改变 **末字边距**。让边距增量取反，可反向移动且保持字形朝向。

5. 闭合路径循环一周时，用线性关键帧让边距变化量等于路径全长。圆的路径长度为 **π × 直径**。输出时排除与首帧重复的末帧。
