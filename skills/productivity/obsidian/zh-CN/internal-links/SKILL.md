---
name: obsidian-internal-links
title: "Wiki 链接、Markdown 链接与路径解析"
description: "选择自动生成链接的语法和路径长度，区分单处显示名与可复用的别名。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["使用 Wiki 链接", "内部链接类型", "别名", "始终更新内部链接"]
sources:
  - title: "Obsidian 帮助 · 内部链接"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%86%85%E9%83%A8%E9%93%BE%E6%8E%A5.md"
  - title: "Obsidian 帮助 · 别名"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%88%AB%E5%90%8D.md"
  - title: "Obsidian 帮助 · 设置"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E8%AE%BE%E7%BD%AE.md"
---

# Wiki 链接、Markdown 链接与路径解析

`设置 > 文件与链接`中有两项链接生成设置，分别控制语法和目标路径。

1. 输入 `[[` 并选择文件。启用**使用 Wiki 链接**时写作 `[[笔记|显示名]]`。关闭后生成 `[显示名](笔记.md)` 形式的 Markdown 链接。路径中的空格写为 `%20`。

2. 在**内部链接类型**选择**尽可能简短的形式**，仅在区分同名文件时补上必要的文件夹路径。

![从 A/Source.md 指向 B/Note.md 的三种路径](./assets/internal-links.svg)

3. **基于当前笔记的相对路径**从来源文件夹起算，用 `../` 返回上级。**基于仓库根目录的绝对路径**从仓库根目录起算。启用**始终更新内部链接**可在重命名时同步修改引用。

4. `|` 后的文字只影响当前链接。在目标笔记的 `aliases` 列表中添加别名，全库即可检索。选择别名会插入实际目标，并以别名显示。
