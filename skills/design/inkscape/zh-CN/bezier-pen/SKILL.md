---
name: inkscape-bezier-pen
title: "贝塞尔切线与钢笔约束"
description: "交替绘制直线与曲线，并控制出射切线。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["钢笔工具", "贝塞尔", "切线", "正交折线"]
sources:
  - title: "Inkscape · 入门指南 · The Pen Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pen-tool.html"
  - title: "Inkscape · 1.4.2 源码 · pen-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/pen-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 贝塞尔切线与钢笔约束

交替绘制直线与曲线，并控制出射切线。

1. 用**钢笔工具 (B)** 选择规则贝塞尔模式。单击创建角点，拖出切线控制柄。柄越长，越多曲线贴近切线。

2. 按 **Control**（**Ctrl**）约束线段或控制柄角度。拖柄时按 **Shift** 仅移动出射柄。

![贝塞尔切线与钢笔约束 · 单击画直线 · 拖出切线 · 正交折线](./assets/controls.svg)

3. 绘制时按 **退格键** 移除上一点，按 **Enter** 结束开放路径。单击起点闭合，单击选中开放路径的端点可续画。

4. 直线模式可忽略误拖。正交模式交替使用互相垂直的方向，按 **Shift** 切换下一段方向。
