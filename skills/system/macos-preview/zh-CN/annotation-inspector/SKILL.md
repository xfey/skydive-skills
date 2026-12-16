---
name: macos-preview-annotation-inspector
title: "用注解检查器定位与批量删除注解"
description: "跨页查找对象、成组选择，并设置新注解的署名。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["注解检查器", "高亮标记和备注", "将姓名添加到注解"]
sources:
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
  - title: "给 PDF 添加备注和对话气泡 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw7450efd7/mac"
  - title: "给 PDF 添加注解 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw11580/mac"
---

# 用注解检查器定位与批量删除注解

跨页查找对象、成组选择，并设置新注解的署名。

1. `工具 > 显示检查器`（`⌘I`）→ **注解检查器**列出当前文稿中的形状、文本框和备注等对象。

2. 点按一行可在对应页面上显示对象。仅查看标记段落与评论时，用`显示 > 高亮标记和备注`打开边栏。

3. 焦点在列表中时，按住 `⌘` 点按各条目或按住 `⇧` 点按以选择连续范围。按 `Delete` 一次移除所选可编辑注解。

![列表 · 跨页汇总  /  定位 · 点按一行  /  删除 · 所选多行](./assets/diagram.svg)

4. 在列表中按 `⌘A` 可全选条目。若焦点在缩略图边栏，则会选中全部页面，按 Delete 会删除页面。

5. 打印展平后的标记没有独立条目。要修改这些对象，需打开保留可编辑注解的 PDF。

6. 在`预览 > 设置 > PDF`中更改**姓名**或取消勾选**将姓名添加到注解**，以设置后续备注。已有评论仍可能带有作者信息。
