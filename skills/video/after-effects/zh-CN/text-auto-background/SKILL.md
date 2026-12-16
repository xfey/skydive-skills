---
name: after-effects-text-auto-background
title: "文本边界：用 sourceRectAtTime() 控制形状尺寸和内边距"
description: "用文本局部边界计算矩形大小与中心，让形状随内容和对齐方式更新。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["自适应底板", "sourceRectAtTime", "表达式", "文本边距"]
sources:
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
  - title: "School of Motion • Anchor Point Expressions in After Effects"
    url: "https://schoolofmotion.com/blog/anchor-point-expressions-in-after-effects"
---

# 文本边界：用 sourceRectAtTime() 控制形状尺寸和内边距

`sourceRectAtTime(time,false)` 返回图层局部坐标中的矩形。`left` 与 `top` 可能为负值，计算中心时要计入这两个偏移。

1. 在点文本下方选 `图层 > 新建 > 形状图层`。将 **父级和链接** 指向文本层。子层的 **锚点** 与 **位置** 均设 **0, 0**，缩放 **100%**、旋转 **0°**，使两个坐标系重合。

2. 在 **内容** 根级用 **添加** 分别加上 **矩形** 和 **填充**。展开 **矩形路径 1**，解除大小的比例约束。

![文本局部边界、字形边界、左右各加 24 像素、更新文本](./assets/diagram.svg)

3. 按住 **Option**（Windows **Alt**）单击 **大小** 秒表，输入 `const r=parent.sourceRectAtTime(time,false); [r.width+48,r.height+24]`。

4. 在矩形路径的 **位置** 上输入 `const r=parent.sourceRectAtTime(time,false); [r.left+r.width/2,r.top+r.height/2]`。

5. 常量 **48** 和 **24** 表示左右各加 **24 像素**、上下各加 **12 像素**。需要固定高度时，将 `r.height+24` 和纵向中心都换成常量。
