---
name: keynote-slide-layouts
title: "幻灯片布局的继承与局部修改"
description: "区分共用图形与可替换内容，保留幻灯片文字并还原局部格式。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["幻灯片布局", "允许分层", "将布局重新应用到幻灯片"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中添加和编辑幻灯片布局 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/add-and-edit-slide-layouts-tan7a2b69972/mac"
  - title: "在 Mac 上的 Keynote 讲演中应用幻灯片布局 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan584189747/16.0/mac/1.0"
  - title: "Mac 上 Keynote 讲演的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfde4a3e6d/16.0/mac/1.0"
---

# 幻灯片布局的继承与局部修改

区分共用图形与可替换内容，保留幻灯片文字并还原局部格式。

1. 选取`显示 > 编辑幻灯片布局`（⇧⌘E）。选中布局后按 Return 创建变体，连按名称可重新命名。

2. 将共用图形直接加到布局上，修改会反映在采用此布局的所有幻灯片上。要在单张幻灯片编辑布局对象，需先将其定义为占位符。

3. 点按布局背景，在“格式”中勾选**允许分层**，即可将幻灯片对象放到布局对象下方。点按**完成**。

![布局（固定图形），幻灯片（局部调整位置），重新应用（保留内容）](./assets/diagram.svg)

4. 选择幻灯片缩略图，通过`格式 > 幻灯片布局`切换布局。在单张幻灯片上移动占位符只影响该页。

5. 按住 ⌃ 点按缩略图，选**将布局重新应用到幻灯片**，还原占位符位置、样式、可见性及背景。共享演示文稿时无法重新应用布局。
