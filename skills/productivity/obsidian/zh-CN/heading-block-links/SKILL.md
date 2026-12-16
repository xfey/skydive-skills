---
name: obsidian-heading-block-links
title: "小标题路径、块 ID 与页面预览"
description: "链接到多级章节或单个段落，在全库查找候选项并就地预览。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["重命名当前小标题", "重命名当前块 ID", "页面预览"]
sources:
  - title: "Obsidian 帮助 · 内部链接"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%86%85%E9%83%A8%E9%93%BE%E6%8E%A5.md"
  - title: "Obsidian 帮助 · 页面预览"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E9%A1%B5%E9%9D%A2%E9%A2%84%E8%A7%88.md"
---

# 小标题路径、块 ID 与页面预览

小标题路径沿文档结构定位。块 ID 可以单独标识没有标题的内容。

1. 输入 `[[笔记#` 选择小标题。多级写成 `[[笔记#甲#乙]]`，当前笔记可简写为 `[[#甲]]`。用 `[[##` 在全库查找小标题。

2. 用 `[[笔记#^` 选择块并生成 ID。`[[^^` 可全库搜索块。在右括号前加 `|显示名` 可缩短显示文字。

![同一篇笔记中的定位范围](./assets/heading-block-links.svg)

3. 手动指定时在段落或列表项末尾加空格和 `^id-1`。整张表、整份列表或整段引用的 ID 要独占一行，前后各留空行。仅用英文字母、数字和连字符。

4. 启用`设置 > 核心插件 > 页面预览`。在编辑视图中按住 `⌘`（`Ctrl`）悬停在链接上即可预览目标。
