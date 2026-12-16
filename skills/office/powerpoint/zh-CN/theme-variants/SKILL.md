---
name: powerpoint-theme-variants
title: "主题颜色、字体对、效果与 THMX 文件"
description: "用主题色槽位以及标题和正文字体，让对象随主题切换。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [设计, 变体, 主题颜色, THMX, POTX]
sources:
  - title: "在 PowerPoint 中创建自己的主题 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/create-your-own-theme-in-powerpoint"
  - title: "在一个演示文稿中使用多个主题 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/use-multiple-themes-in-one-presentation"
  - title: "创建并保存 PowerPoint 模板 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/create-and-save-a-powerpoint-template"
---

# 主题颜色、字体对、效果与 THMX 文件

展开`设计 > 变体`。**颜色**包含四种文字和背景色、六种强调色和两种超链接颜色。填充时选**主题颜色**下的强调色即可随配色变化。

1. Windows 在**颜色 > 自定义颜色**中编辑色槽，Mac 可在`设计 > 变体 > 颜色`中选取配色。直接指定的 RGB 填充不随强调色改变。

2. **字体**切换标题和正文的字体对。Windows 还提供**自定义字体**与**效果**，后者切换线条、填充和阴影的预设组合。Mac 在**变体**中选字体组。

![主题颜色 (强调色 1–6)，新变体 (强调色 1–6)，固定 RGB (保持原色)](./assets/theme-variants.svg)

3. 展开`设计 > 主题 > 保存当前主题`得到 `.thmx`。要保留预设页面及内容，另存为 PowerPoint 模板（`.potx`）。

4. 混用主题时，先选中幻灯片缩略图，右键单击主题，选**应用于选定幻灯片**。不同设计可分别使用各自的母版。
