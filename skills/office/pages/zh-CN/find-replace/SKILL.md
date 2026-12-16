---
name: pages-find-replace
title: "查找与替换不可见字符"
description: "限制字词匹配范围，区分分段、换行、制表、分页与分栏标记。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["查找与替换", "全字匹配", "区分大小写", "不可见元素"]
sources:
  - title: "在 Mac 上的 Pages 文稿中查找和替换文本 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan72486d0d/15.4/mac/1.0"
  - title: "在 Mac 上查看格式符号 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan322bf978a/14.3/mac/1.0"
  - title: "Mac 上 Pages 文稿的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tanc0ffef022/15.1/mac/1.0"
---

# 查找与替换不可见字符

限制字词匹配范围，区分分段、换行、制表、分页与分栏标记。

1. 按 ⌘F 或选取`显示 > 显示查找与替换`。⌘E 会把所选文字放入搜索栏。使用左侧弹出式菜单切换为“查找与替换”。

2. 可同时选“全字匹配”和“区分大小写”。搜索范围包括页眉、批注、文本框、注释和表格。按 ⌘G 前进，⇧⌘G 后退。

3. 支持格式符号搜索的版本可输入 `\n` 查找分段符、`\i` 查找换行符、`\t` 查找制表符、`\p` 查找分页符、`\c` 查找分栏符。按 ⇧⌘I 可在原文显示标记。

![分段符（Return），换行符（Shift + Return），制表符（下一制表位），分页与分栏（强制分隔）](./assets/diagram.svg)

4. “替换”仅修改当前匹配项。“替换并查找”修改后前进。下栏留空时，“全部替换”会删除全部可编辑的匹配项。

5. 公式单元格中的匹配项无法这样替换。替换普通数值单元格显示的分数也会改变底层数值。按 Esc 关闭查找窗口。
