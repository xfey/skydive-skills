---
name: inkscape-shape-builder
title: "图形生成工具的区域编辑"
description: "在提交结果前预览区域合并或擦除。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["图形生成工具", "X", "添加到图形", "从图形移除"]
sources:
  - title: "Inkscape · 入门指南 · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 源码 · booleans-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/booleans-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 图形生成工具的区域编辑

在提交结果前预览区域合并或擦除。

1. 选中重叠对象，按 **X** 启用**图形生成工具**。悬停可逐个高亮封闭区域。

2. 选**添加到图形**。单击保留一个区域，连续拖过相邻区域将其合并。另起一次手势可生成独立块。

![图形生成工具的区域编辑 · 初始区域 · 添加区域 · 擦除区域](./assets/controls.svg)

3. 用**从图形移除**擦除区域。按住 **Shift** 临时反转模式。明确选取保留区域后，未选块可能被舍弃。

4. 松开拖动，再按 **Enter** 或**接受**完成。**Esc** 先取消正在进行的手势，空闲时再按可放弃本次编辑。
