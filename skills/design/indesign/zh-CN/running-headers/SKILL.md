---
name: indesign-running-headers
title: "从段落样式或字符样式提取动态页眉"
description: "提取页面上第一个或最后一个样式匹配项，处理没有新匹配项的页面。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文本变量", "动态页眉", "页面上的第一个", "页面上的最后一个"]
sources:
  - title: "创建页眉和页脚"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/create-running-headers-footers.html"
  - title: "创建和管理文本变量"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-manage-text-variables.html"
  - title: "文本变量概述"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/text-variables-overview.html"
---

# 从段落样式或字符样式提取动态页眉

动态页眉变量读取带指定样式的文字，在独立框架中显示结果。

1. **来源**　打开 `文字 > 文本变量 > 定义 > 新建`。整段标题选**动态页眉（段落样式）**，只取标出的词组选**动态页眉（字符样式）**，再指定来源样式。

2. **取值**　在使用中选择页面上的第一个或最后一个。当前页没有匹配项时沿用前页最近一次匹配。首次匹配之前结果为空。

![页面上的第一个 · 提取首个匹配段落 · 页面上的最后一个 · 末项沿用到无匹配的下一页](./assets/running-headers.svg)

3. **加工**　在变量定义中设置前置文本、后置文本、删除结尾标点及更改大小写。这些变化只作用于变量结果。

4. **插入**　在主页框架用 `文字 > 文本变量 > 插入变量` 选择变量，给页眉另设段落样式。变量作为整体不能换行，长标题可用字符样式标出短名称。
