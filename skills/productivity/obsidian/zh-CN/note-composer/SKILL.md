---
name: obsidian-note-composer
title: "笔记重组中的选区提取与整篇合并"
description: "移动选区或整篇笔记，控制插入位置，设置原文替代方式与模板。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["笔记重组", "将所选内容移动到其他笔记中", "将当前笔记合并到其他笔记中", "替代原文的方式"]
sources:
  - title: "Obsidian 帮助 · 笔记重组"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E7%AC%94%E8%AE%B0%E9%87%8D%E7%BB%84.md"
  - title: "Obsidian 帮助 · 内部链接"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%86%85%E9%83%A8%E9%93%BE%E6%8E%A5.md"
---

# 笔记重组中的选区提取与整篇合并

提取会保留源笔记。合并则把整篇内容移入目标，并把指向源笔记的链接更新到目标。

1. 启用`设置 > 核心插件 > 笔记重组`。在编辑视图选中文字，右键选**将所选内容移动到其他笔记中**。输入新名称并按 `⌘Enter`（`Ctrl+Enter`），将选区移入新笔记。

2. 处理整篇时按 `⌘P`（`Ctrl+P`），执行**将当前笔记合并到其他笔记中**并选择目标。确认**合并**后源文件会被移除。

![内容顺序与源文件去向](./assets/note-composer.svg)

3. 两种操作中，回车都追加到已有目标末尾，`Shift+Enter` 放到开头。到`设置 > 笔记重组 > 替代原文的方式`选择**链接存放移动内容的笔记**、**插入存放移动内容的笔记**或**无**。

4. 为新目标配置**模板文件位置**。`{{fromTitle}}` 和 `{{newTitle}}` 分别代表源与目标名称。`{{content}}` 指定移动内容的位置，省略时追加在模板末尾。
