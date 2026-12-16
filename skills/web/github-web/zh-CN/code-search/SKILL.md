---
name: github-web-code-search
title: "代码搜索范围与符号查询"
description: "结合存储库、路径和语言限定符查找定义或文件内容。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Code Search", "repo:", "path:", "symbol:", "language:"]
sources:
  - title: "GitHub Docs · 了解GitHub代码搜索语法"
    url: "https://docs.github.com/zh/search-github/github-code-search/understanding-github-code-search-syntax"
  - title: "GitHub Docs · 在GitHub上导航代码"
    url: "https://docs.github.com/zh/repositories/working-with-files/using-files/navigating-code-on-github"
---

# 代码搜索范围与符号查询

1. 按 `/`，输入 `repo:OWNER/REPO language:python symbol:parse`，按 Enter 选 **Code**。将所有者与库名一起替换。

2. 将单库范围换成 `org:ORG`，即可搜索该组织拥有且你有权访问的存储库。

3. 裸关键词可匹配路径或内容。`content:"class Parser"` 要求正文中包含这一完整短语。

![repo:OWNER/REPO → 存储库 · path:/src/**/*.py → Python 文件路径 · symbol:parse → 符号定义](./assets/code-search.svg)

4. `path:src/` 匹配部分路径。通配模式开头的斜杠限定从根目录匹配，`**` 可跨目录。

5. `language:go symbol:WithContext` 返回解析出的定义，仅支持部分语言。去掉 `symbol:` 可一并搜索文本用例。

6. 打开结果后用符号窗格查看引用。代码搜索针对默认分支，大文件或未编入索引的文件可能缺失。
