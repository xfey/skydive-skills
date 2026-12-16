---
name: wps-office-writer-equations
title: "公式编辑器与 LaTeX 输入"
description: "嵌套分式与根式，区分新版与旧版公式入口。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "LaTeX", "分子", "分母", "分式"]
sources:
  - title: "WPS文字插入公式功能指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742024711884802"
  - title: "Guide to Inserting Equations in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063660796170241-guide-to-inserting-equations-in-wps-docs-for-mac"
  - title: "How can we use equation editor in WPS Writer"
    url: "https://www.wps.com/academy/how-can-we-use-equation-editor-in-wps-writer-quick-tutorials-1861509/"
---

# 公式编辑器与 LaTeX 输入

Mac 版文字从 `插入 > 公式` 选择新公式，Windows 版用 `插入 > 公式 > 插入公式`。旧版编辑器在支持它的版本中单列。

1. 选择分式结构，点分子占位框，在框内再插入根式。输入分母前先点下方占位框。

2. 同一菜单选 **插入LaTeX**，输入 `\frac{\sqrt{x+1}}{n}`。花括号限定根号与分母各自的作用范围。

![分子 · 分母 · 分式](./assets/writer-equations.svg)

3. Windows 版帮助注明 LaTeX 入口需 12.1.0.20754 或更高版本。没有该项时可用结构模板。

4. 点击公式外完成。再选公式可在 **公式助手** 调整符号与字号。贴入的截图没有可编辑结构。
