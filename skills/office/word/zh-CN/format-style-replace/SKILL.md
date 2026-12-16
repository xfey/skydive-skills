---
name: word-format-style-replace
title: "只替换格式与批量迁移样式"
description: "保留原文批量替换段落样式，或只为通配符命中的字符设置格式。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["替换", "格式", "样式", "不限定格式"]
sources:
  - title: "查找和替换Word中的文本 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/find-and-replace-text-in-word"
  - title: "在 Word 中自定义或创建新样式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/customize-or-create-new-styles"
---

# 只替换格式与批量迁移样式

**查找和替换**的两个输入框分别保存文字与格式条件。即使框内没有文字，样式条件仍可能生效。

1. 展开`编辑 > 查找 > 高级查找和替换 > 替换`（Windows `Ctrl+H > 更多`）。关闭通配符。分别点入两个框，选**不限定格式**清除旧条件。

2. **查找内容**留空，选`格式 > 样式`指定源段落样式。再点入空白的**替换为**框，用同样方法指定目标样式。

![文字框留空，只替换样式](./assets/format-style-replace.svg)

3. 查看两框下方的格式说明。**全部替换**会更换样式并保留原文。手动加粗或着色可能仍在。

4. 若只加粗数字，先清除两端样式条件，启用**使用通配符**，查找 `[0-9]@`，替换为 `^&` 并设`格式 > 字体 > 加粗`。再次查找前清掉这些条件。
