---
name: github-web-search-regex
title: "正则表达式与布尔代码搜索"
description: "组合备选条件、排除路径，用锚点匹配完整符号名。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Code Search", "regex", "AND", "OR", "NOT"]
sources:
  - title: "GitHub Docs · 了解GitHub代码搜索语法"
    url: "https://docs.github.com/zh/search-github/github-code-search/understanding-github-code-search-syntax"
---

# 正则表达式与布尔代码搜索

1. 按 `/`，输入 `(read OR write) AND language:go NOT path:test/`，按 Enter 选择 **Code**。

2. 词间空格相当于 `AND`。用括号包住备选词，使语言和排除条件同时作用于两项。

3. 用 `"read buffer"` 匹配固定短语，或用 `/read\s+buffer/` 匹配不同长度的空白。正则表达式两侧要加斜杠。

![(read OR write) → 任一词 · AND language:go → 仅保留 Go · NOT path:test/ → 排除测试目录](./assets/search-regex.svg)

4. `path:/^src\/.*\.go$/` 限定目录开头和扩展名结尾。内部斜杠写作 `\/`，字面句点写作 `\.`。

5. `symbol:/^Parse$/` 匹配完整符号名。区分文本大小写可用 `content:/(?-i)Parse/`。

6. 不支持环视断言。`NOT content:"deprecated"` 会排除含该文本的整个文件，即使它出现在另一行。
