---
name: figma-branch-review
title: "分支同步、冲突处理与合并评审"
description: "同步主文件更新，逐项解决冲突，区分分支评审、合并与组件库发布。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [文件分支, 合并, 冲突解决, 设计评审]
sources:
  - title: "Guide to branching"
    url: "https://help.figma.com/hc/en-us/articles/360063144053-Guide-to-branching"
  - title: "Get updates from main files"
    url: "https://help.figma.com/hc/en-us/articles/5665728006423-Get-updates-from-main-files"
  - title: "Request a branch review"
    url: "https://help.figma.com/hc/en-us/articles/5691414603543-Request-a-branch-review"
  - title: "Merge branch into main file"
    url: "https://help.figma.com/hc/en-us/articles/5691189138839-Merge-branch-into-main-file"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 分支同步、冲突处理与合并评审

分支适用于支持该功能的 Organization、Enterprise、Government 或 K–12 Education 方案。完整操作需 Full 席位和主文件编辑权限。

- 在主文件名称菜单选 **Create branch…** 并命名。合并前，分支修改与主文件保持独立。

- 主文件有更新时，在分支名称菜单选 **Update from main…**。主文件的更新会整批引入。

- 如有冲突，点 **Resolve conflicts**，逐项选择 **Pick main file** 或 **Pick branch**，再点 **Next → Apply changes**。若两边都要保留一部分，应用后在分支补齐另一处修改。

![先从主文件更新分支，再把评审后的改动合回主文件](./assets/branch-review.svg)

- 用 **Review and merge changes…** 打开差异视图。需要评审时添加评审人，点 **Request review**，写明变更，再点 **Send to reviewers**。

- **Merge** 把改动合入主文件并归档分支。合并人需有主文件编辑权限。若要分发库更新，还需单独发布主文件中的库。回到主文件后，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Show version history** 查看合并记录。
