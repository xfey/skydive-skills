---
name: obsidian-link-mentions
title: "反向链接、出链与未链接提及"
description: "双向检查链接，将名称匹配转为链接，在笔记底部显示反向引用。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["反向链接", "出链", "提到当前文件名", "在标签页中显示反向链接"]
sources:
  - title: "Obsidian 帮助 · 反向链接"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%8F%8D%E5%90%91%E9%93%BE%E6%8E%A5.md"
  - title: "Obsidian 帮助 · 出链"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%87%BA%E9%93%BE.md"
  - title: "Obsidian 帮助 · 别名"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%88%AB%E5%90%8D.md"
---

# 反向链接、出链与未链接提及

对于 `A → B`，A 的出链指向 B，B 的反向链接来自 A。两个面板也会识别纯文字提及。

1. 在`设置 > 核心插件`启用**反向链接**和**出链**。按 `⌘P`（`Ctrl+P`）执行**显示反向链接列表**或**显示出链列表**。

2. 在**反向链接**中展开**链接当前文件**查看来源。**提到当前文件名**查找其他笔记中出现的当前名称或别名。悬停命中项并点**转为链接**修改来源。

![同一条引用的两个观察方向](./assets/link-mentions.svg)

3. **出链**中的**当前笔记中的链接**列出目标，**当前笔记中潜在的链接**在当前笔记里查找其他文件的名称和别名。悬停核对路径后再链接。

4. 用**筛选**缩小反向链接范围。对当前笔记执行**在标签页中显示反向链接**，或在`设置 > 反向链接`中启用**在标签页中显示反向链接**作为新标签页默认设置。
