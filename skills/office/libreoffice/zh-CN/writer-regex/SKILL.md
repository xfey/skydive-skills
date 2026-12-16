---
name: libreoffice-writer-regex
title: "查找与替换中的正则表达式"
description: "区分手动换行、段落边界及替换时的捕获组。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "查找与替换", "正则表达式", "捕获组"]
sources:
  - title: "在文字搜索中使用正则表达式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/search_regexp.html"
  - title: "正则表达式列表"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/02100001.html"
  - title: "用于 LibreOffice Writer 的快捷键"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/04/01020000.html"
---

# 查找与替换中的正则表达式

按 `⌘⌥F`（`Ctrl+H`）打开`编辑 > 查找与替换`，展开其他选项，勾选**正则表达式**。

1. 查找框中的 `\n` 匹配手动换行（`Shift+Return`）。单独的 `$` 可匹配段落分隔，`^$` 匹配空段落。

2. 替换框中的 `\n` 会插入段落分隔。因此查找 `\n` 并替换为 `\n` 可以把软换行改成分段。

![查找 \n · 替换 \n · 捕获组](./assets/writer-regex.svg)

3. 替换时用 `&` 表示整个匹配项。查找 `([0-9]+)-([0-9]+)`，用 `$2/$1` 交换两组数字的位置。

4. 可把操作限制在当前选区。普通字符模式无法跨越 Writer 的两个段落。
