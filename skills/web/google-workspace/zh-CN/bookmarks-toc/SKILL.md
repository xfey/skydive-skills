---
name: gws-bookmarks-toc
title: "书签交叉引用与目录更新"
description: "链接到指定段落，再根据标题生成可刷新的目录。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 文档", "书签", "交叉引用", "目录"]
sources:
  - title: "使用链接和书签"
    url: "https://support.google.com/docs/answer/45893?hl=zh-Hans"
  - title: "在文档中添加标题或目录"
    url: "https://support.google.com/docs/answer/116338?hl=zh-Hans"
---

# 书签交叉引用与目录更新

**Google 文档 → 光标放在目标位置 → 插入 → 书签**

- 书签定位到具体位置，不改变段落样式。适合无需纳入标题层级的图、注释或表格。

- 在别处选中引用文字，按 `⌘K`（`Ctrl+K`）或点“插入 → 链接”，在“书签”中选目标，点“应用”。

- 交叉引用章节时可在同一链接窗口选择标题。手动输入的链接文字不会随目标改名而更新。

![书签 → 精确位置 · 标题链接 → 章节 · 刷新目录 → 标题列表](./assets/diagram.svg)

- 先应用标题样式，再点“插入 → 页面元素 → 目录”。选择显示样式，各条目会链接到文档标题。

- 选中目录，点“更多目录选项 → 更多选项”设置显示级别与缩进。不分页模式下目录格式调整受限。

- 增改标题后点目录上的“刷新”。移除书签会使指向它的链接失效，应先更改相关链接目标。
