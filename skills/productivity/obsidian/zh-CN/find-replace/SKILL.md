---
name: obsidian-find-replace
title: "单篇笔记中查找、全选匹配项与替换"
description: "逐项浏览、选中所有匹配项，或一次替换当前文件中的文字。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["查找并替换", "查找全部", "全部替换"]
sources:
  - title: "Obsidian 帮助 · 查找与替换"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E6%9F%A5%E6%89%BE%E4%B8%8E%E6%9B%BF%E6%8D%A2.md"
  - title: "Obsidian 帮助 · 多光标模式"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%A4%9A%E5%85%89%E6%A0%87%E6%A8%A1%E5%BC%8F.md"
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
---

# 单篇笔记中查找、全选匹配项与替换

编辑器查找栏作用于当前笔记。全库搜索另用 `⇧⌘F`（`Ctrl+Shift+F`）打开。

1. 按 `⌘F`（`Ctrl+F`）或选`更多选项 > 查找…`。输入文字后，用**前一个**与**后一个**逐项移动。

2. 在编辑视图用**查找全部**选中所有匹配文字。键入内容将改写各选区。退出查找栏后按 `Esc` 可恢复单光标。

![选择与替换的作用范围](./assets/find-replace.svg)

3. 按 `⌥⌘F`（`Ctrl+H`），或在命令面板执行**在笔记中查找并替换**。填写**查找…**与**替换…**。

4. 选**替换**只修改当前项，**全部替换**则作用于本文件所有匹配项。替换框留空可删除匹配文字。
