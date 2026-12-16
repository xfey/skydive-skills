---
name: powerpoint-morph-matching
title: "平滑切换与 !! 对象强制匹配"
description: "配对相邻页面的对象，控制平滑切换按对象、单词或字符过渡。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [平滑, 选择窗格, 效果选项, "!!", 切换]
sources:
  - title: "平滑切换：提示和技巧 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/morph-transition-tips-and-tricks"
  - title: "使用键盘快捷方式创建 PowerPoint 演示文稿 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
---

# 平滑切换与 !! 对象强制匹配

选中幻灯片，按 ⌘⇧D（Windows 为 Ctrl+Shift+D）复制。在第二页调整位置、大小、旋转或填充。直接修改副本有利于自动匹配。

1. 要匹配分别绘制的形状，打开`开始 > 排列 > 选择窗格`（Windows 可按 Alt+F10）。双击对象名，在两页上输入相同的名称，如 `!!A`。

2. 使用两个半角感叹号。同一名称在每页只出现一次，两端类型要一致，例如图片配图片。带前缀的对象不会匹配无前缀对象。

![幻灯片 1 (!!A)，平滑 (一对一)，幻灯片 2 (!!A)](./assets/morph-matching.svg)

3. 在**目标页**应用`切换 > 平滑`，设置**持续时间**后预览。在**效果选项**中选**对象**处理形状，或选**单词**、**字符**重排文本。

4. 图表会交叉淡化。自绘轮廓应保持顶点数相近、绘制方向一致。多个孔洞可能使形状无法平滑变形。
