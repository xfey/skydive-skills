---
name: indesign-nested-styles
title: "嵌套样式、分隔符与嵌套行样式"
description: "按分隔符出现次数或排版后的行数依次应用字符样式。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["嵌套样式", "嵌套行样式", "首字下沉和嵌套样式"]
sources:
  - title: "创建嵌套样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/created-nested-styles.html"
  - title: "结束或移除嵌套样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/end-or-remove-a-nested-style.html"
---

# 嵌套样式、分隔符与嵌套行样式

嵌套样式从每段开头顺序推进。行样式在文字重排后按实际行数重新计算范围。

1. **规则**　打开 `文字 > 段落样式`，双击样式，选**首字下沉和嵌套样式 > 新建嵌套样式**，指定字符样式、次数与分隔符。

2. **到**第 1 个斜杠会包含斜杠，**直到**第 1 个斜杠则在斜杠前停止。若缺少分隔符，样式可能延伸至段尾。

![到第 1 个斜杠 · 包含分隔符 · 直到第 1 个斜杠 · 分隔符归入下一段范围](./assets/nested-styles.svg)

3. **顺序**　每条规则接续前一条。[无] 跳过一段，[重复] 循环指定数量的前置规则。可插入“在此处结束嵌套样式”特殊字符作为不可见边界。

4. **按行**　在嵌套行样式下选**新建行样式**，指定字符样式和行数。两类规则设置同一属性时，以按分隔符划分的嵌套样式为准。
