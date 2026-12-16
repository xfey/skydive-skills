---
name: obsidian-vault-switcher
title: "仓库切换、独立设置与目录迁移"
description: "打开已有目录为仓库，切换独立仓库，通过管理窗口移动已关闭的仓库。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["管理仓库", "打开本地仓库", "移动仓库…", ".obsidian"]
sources:
  - title: "Obsidian 帮助 · 管理仓库"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%96%87%E4%BB%B6%E4%B8%8E%E6%96%87%E4%BB%B6%E5%A4%B9/%E7%AE%A1%E7%90%86%E4%BB%93%E5%BA%93.md"
  - title: "Obsidian 帮助 · 设置文件夹"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%96%87%E4%BB%B6%E4%B8%8E%E6%96%87%E4%BB%B6%E5%A4%B9/%E8%AE%BE%E7%BD%AE%E6%96%87%E4%BB%B6%E5%A4%B9.md"
  - title: "Obsidian 帮助 · Obsidian 的储存机制"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%96%87%E4%BB%B6%E4%B8%8E%E6%96%87%E4%BB%B6%E5%A4%B9/Obsidian%20%E7%9A%84%E5%82%A8%E5%AD%98%E6%9C%BA%E5%88%B6.md"
---

# 仓库切换、独立设置与目录迁移

仓库是拥有独立链接索引、搜索范围与设置的文件夹。不同窗口可以对应不同仓库。

1. 点左下角仓库名，选**管理仓库…**，或按 `⌘P`（`Ctrl+P`）执行**管理仓库**。选择列表中的仓库即可打开或切到对应窗口。

2. 用**新建仓库**建立空仓库。已有 Markdown 文件时用`打开本地仓库 > 打开`，选择包含这些文件的目录。

![两个仓库根目录各自保存配置](./assets/vault-switcher.svg)

3. 每个根目录通常有独立的隐藏 `.obsidian/` 文件夹，保存设置、插件状态和布局。打开本地仓库会就地建立索引。

4. 保留仓库管理窗口，关闭目标仓库窗口。用对应的 ⋯ 菜单执行**重命名仓库…**或**移动仓库…**。**从仓库列表中移除**只移除入口，磁盘目录仍在。
