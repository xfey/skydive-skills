---
name: github-web-web-editor
title: "在 github.dev 中跨文件编辑"
description: "在浏览器中暂存所选更改，一次提交到指定分支。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "github.dev", "Source Control", "Commit & Push"]
sources:
  - title: "GitHub Docs · 在 GitHub 中使用网页版 VS Code"
    url: "https://docs.github.com/zh/codespaces/the-githubdev-web-based-editor"
  - title: "GitHub Docs · 键盘快捷方式"
    url: "https://docs.github.com/zh/get-started/accessibility/keyboard-shortcuts"
---

# 在 github.dev 中跨文件编辑

1. 登录后在存储库或拉取请求页按 `.` 打开 **github.dev**，按 `>` 则另开标签页。

2. 文件页铅笔旁的菜单也可选 **github.dev**。网页编辑器不提供运行构建所需的计算环境。

3. 点状态栏的分支名，切换分支或输入名称并选 **Create new branch**。

![Changes → 浏览器本地存储 · Staged Changes → 选中的文件 · Commit & Push → 远程分支](./assets/web-editor.svg)

4. 从 **Explorer** 打开文件。尚未提交的修改保存在浏览器中，清除站点数据可能导致修改丢失。

5. 在 **Source Control → Changes** 查看差异。点文件旁的 **+** 暂存单个文件，点 **Changes** 旁的 **+** 暂存全部。

6. 输入提交消息并点 **Commit & Push**。没有写入权限时按提示创建分支存储库，再点拉取请求图标提议更改。
