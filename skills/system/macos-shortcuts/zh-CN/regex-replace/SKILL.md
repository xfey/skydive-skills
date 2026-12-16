---
name: macos-shortcuts-regex-replace
title: "用正则表达式替换文本"
description: "重排捕获组，限定行首行尾并保留未匹配内容。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["替换文本", "正则表达式", "捕获组"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "测试操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda75604f37/7.0/mac/26"
---

# 用正则表达式替换文本

重排捕获组，限定行首行尾并保留未匹配内容。

1. 搜索**替换文本**。第一栏输入查找表达式，第二栏输入替换内容，最后的记号指定来源。

2. 展开操作并打开**正则表达式**。关闭时，圆括号和方括号都按字面字符查找。

3. 查找 `([A-Z]+)-([0-9]+)`，替换为 `$2/$1`。`AB-042` 会变成 `042/AB`，周围文字保留。

![输入 — AB-042 → 替换为 — $2/$1 → 输出 — 042/AB](./assets/diagram.svg)

4. 处理多行输入时用 `(?m)^` 和 `$` 匹配行首和行尾。在正则模式下用 `\.` 查找句点本身。

5. 替换栏留空可删除所有匹配片段。可用**快速查看**对照输入和结果，再将输出交给下一次替换。
