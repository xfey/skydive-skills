---
name: inkscape-selectors-css
title: "CSS 选择器与样式优先级"
description: "用可复用规则匹配元素并诊断行内样式覆盖。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择器和 CSS", "类选择器", "ID 选择器", "行内样式"]
sources:
  - title: "Inkscape · 入门指南 · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 源码 · selectorsdialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/selectorsdialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# CSS 选择器与样式优先级

用可复用规则匹配元素并诊断行内样式覆盖。

1. 按 **⇧⌘Q**（**Ctrl+Shift+Q**）打开**对象 → 选择器和 CSS**。用添加控件输入选择器，展开查看匹配对象。

2. 用 **path** 匹配元素名，**.accent** 匹配共用类，**#detail** 匹配唯一 ID。在**编辑 → XML 编辑器**核对 class 与 id 属性。

![CSS 选择器与样式优先级 · 元素 · 类选择器 · ID 选择器](./assets/controls.svg)

3. 在规则编辑器添加属性，例如给 fill 赋值 **#008899**。重要性与优先级相同的规则中，后面的声明生效。

4. 普通行内样式会覆盖普通类规则。只移除冲突的行内属性即可让共用规则接管，其余本地声明可保留。
