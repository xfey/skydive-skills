---
name: github-web-symbols
title: "符号窗格、定义与引用"
description: "从调用处跳到定义，并在存储库中追踪其他引用。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Symbols", "Definition", "References"]
sources:
  - title: "GitHub Docs · 在GitHub上导航代码"
    url: "https://docs.github.com/zh/repositories/working-with-files/using-files/navigating-code-on-github"
  - title: "GitHub Docs · 键盘快捷方式"
    url: "https://docs.github.com/zh/get-started/accessibility/keyboard-shortcuts"
---

# 符号窗格、定义与引用

1. 打开 **Code → 文件**，点代码上方的方框代码图标打开 **Symbols**，在列表中查找类或函数。

2. 将鼠标移到源码中的名称上，点高亮的调用，再选 **Definition** 下的位置即可跳转到定义。

3. 光标停在符号上时按 **⌘Enter**（Windows/Linux 用 **Ctrl+Enter**），高亮各处匹配并在窗格内定位符号。

![parse() → 调用位置 · Definition → 函数体 · References → 其他调用处](./assets/symbols.svg)

4. 用上下箭头逐个查看引用，或在 **In this file** 下直接选某一处。

5. 点 **Search for this symbol in this repository** 扩展到整个存储库。点 **All Symbols** 返回文件大纲。

6. 导航取决于语言支持。同名时核对路径和签名。`symbol:parse` 代码搜索只返回定义。
