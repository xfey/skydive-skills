---
name: libreoffice-writer-style-inspector
title: "样式检视器与格式覆盖"
description: "在 Writer 中追溯属性来自继承样式还是直接格式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "样式检视器", "继承", "直接格式"]
sources:
  - title: "Style Inspector"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/style_inspector.html"
  - title: "从选项中更新样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/stylist_update.html"
---

# 样式检视器与格式覆盖

把光标放在目标文字中，从`视图 > 侧边栏`的图标栏打开**样式检视器**。

1. 展开段落样式层级。上级样式提供默认值，下级样式可以覆盖同一属性。

2. 单独展开字符样式。灰显属性已被覆盖。将光标移至另一处，对照同一属性。

![上级样式 · 字符样式 · 直接格式](./assets/writer-style-inspector.svg)

3. 直接格式分组显示局部例外。选中文字，执行`格式 > 清除直接格式`以恢复样式效果。

4. 要统一修改所有使用处，转到**样式**编辑对应样式。检视器本身只供查看。
