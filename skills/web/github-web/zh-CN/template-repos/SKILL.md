---
name: github-web-template-repos
title: "模板存储库与独立历史"
description: "从文件结构生成独立存储库，并决定复制哪些分支。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["存储库", "Template repository", "Use this template", "Include all branches"]
sources:
  - title: "GitHub Docs · 创建模板仓库"
    url: "https://docs.github.com/zh/repositories/creating-and-managing-repositories/creating-a-template-repository"
  - title: "GitHub Docs · 从模板创建仓库"
    url: "https://docs.github.com/zh/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template"
---

# 模板存储库与独立历史

1. 以管理员身份在来源库打开 **Settings → General**，勾选 **Template repository**。包含 Git LFS 文件的库不能作为模板。

2. 在模板的 **Code** 页点 **Use this template → Create a new repository**。

3. 选择所有者、库名和可见性。默认只复制默认分支中的文件和目录。

![默认 → 一个起始文件树 · Include all branches → 各分支历史独立 · Fork → 共享提交历史](./assets/template-repos.svg)

4. 勾选 **Include all branches** 可一并复制其他分支的文件树。生成的分支历史互不相关，无法直接在它们之间通过普通拉取请求合并。

5. 点 **Create repository from template**。新库从独立的初始提交开始，不继承模板的提交链。

6. 模板后续修改不会同步。需要共享历史并向上游提交拉取请求时用 **Fork**。
