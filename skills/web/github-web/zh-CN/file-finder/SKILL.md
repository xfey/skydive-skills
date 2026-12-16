---
name: github-web-file-finder
title: "存储库快捷键与文件查找器"
description: "切换存储库选项卡，在指定分支上按路径查找文件。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Go to file", "Keyboard shortcuts", "File Finder"]
sources:
  - title: "GitHub Docs · 键盘快捷方式"
    url: "https://docs.github.com/zh/get-started/accessibility/keyboard-shortcuts"
  - title: "GitHub Docs · 在GitHub上查找文件"
    url: "https://docs.github.com/zh/search-github/searching-on-github/finding-files-on-github"
---

# 存储库快捷键与文件查找器

1. 在 **Code** 选择分支或标记，按 `t` 或点 **Go to file**，输入部分路径或文件名。

2. 用 ↑/↓ 选中结果，按 Enter 打开。在文件内按 `l` 并输入行号即可跳转。

3. 查找器默认跳过 `vendor`、`build` 等目录。可按 `/`，用 `path:vendor/` 搜索已编入索引的代码。

![t → 查找文件 · / → 搜索 GitHub · ? → 本页快捷键](./assets/file-finder.svg)

4. 离开文本框后依次按键，`g c` 打开 **Code**，`g i` 打开 **Issues**。

5. `g p` 打开 **Pull requests**，`g a` 打开 **Actions**，`g n` 进入通知收件箱。

6. 按 `?` 查看本页快捷键。单字母键无效时，检查个人 **Settings → Accessibility → Keyboard shortcuts**。
