---
name: indesign-grep-styles
title: "实时 GREP 样式与匹配边界"
description: "在指定段落样式内为每个实时匹配项自动套用字符样式。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["GREP 样式", "字符样式", "前瞻", "正则表达式"]
sources:
  - title: "创建 GREP 样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/create-grep-styles.html"
  - title: "构建 GREP 表达式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/construct-a-grep-expression.html"
---

# 实时 GREP 样式与匹配边界

GREP 样式随文字变化重新计算格式。规则保存搜索表达式和字符样式，无需替换文字。

1. **范围**　在 `窗口 > 样式 > 段落样式` 编辑段落定义，选 **GREP 样式 > 新建 GREP 样式**。在**应用样式**中选择仅定义所需属性的字符样式。

2. **匹配**　在**更改为文本**表达式栏输入 `\d+(?=%)`。数字部分匹配一位或多位，正向前瞻要求后接百分号，百分号本身保留原格式。

![正向前瞻 · 仅匹配百分号前的数字 · 包含百分号 · 小数部分可选](./assets/grep-styles.svg)

3. **扩展**　用 `\d+(?:\.\d+)?%` 可连同百分号匹配整数和小数。可选组包含一个英文句点和至少一位数字。兼容全角百分号时把末尾改成 `[%％]`。

4. **编辑**　删去百分号，匹配即消失。多条规则范围重叠时让各字符样式分别控制不同属性。一次性改写文字可用 `编辑 > 查找/更改 > GREP`。
