---
name: indesign-conditional-text
title: "条件文本与可见性集合"
description: "在同一篇文章中保留多个内容版本，保存可见条件的组合。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["条件文本", "条件集", "指示器"]
sources:
  - title: "条件文本概述"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/conditional-text-overview.html"
  - title: "创建和编辑条件文本"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-edit-conditional-text.html"
  - title: "使用条件集"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/conditional-and-variable-text/use-condition-sets.html"
---

# 条件文本与可见性集合

隐藏条件文本会触发重排。无条件文字在各版本中始终保留。

1. **定义**　打开 `窗口 > 文字和表 > 条件文本`，选**新建条件**。设名称、指示器样式与颜色。可在编辑时显示指示器而不印出。

2. **分配**　选中文字，包括该版本独有的空格或回车。单击条件即可应用。按住 `⌥`（`Alt`）单击可替换其他条件。[无条件] 清除条件。

![显示 A · 隐藏 B · 兼有 A 与 B 的文字仍显示 · 全部隐藏 · 无条件文字向前补位](./assets/conditional-text.svg)

3. **可见性**　单击眼睛。兼有 A、B 的文字只要满足任一可见条件就仍显示。两者都隐藏时，搜索、打印和导出均排除这段文字。

4. **集合**　选**显示选项 > 集合 > 创建新集合**保存当前组合。修改后用**重新定义**写入。切换集合可能改变页数与引用页码。
