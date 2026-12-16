---
name: libreoffice-writer-page-styles
title: "页面样式与纸张方向切换"
description: "单独设置横向页，指定分页后使用的版式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "页面样式", "手动分隔符", "横向"]
sources:
  - title: "创建和应用页面样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/pagestyles.html"
  - title: "修改页面方向 (横向或纵向)"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/pageorientation.html"
---

# 页面样式与纸张方向切换

打开`视图 > 样式 > 页面样式`。页面样式控制连续页面的边距、方向、分栏及页眉区域。

1. 双击样式可能改变整段连续页面。要另起版式，先将光标置于首段之前。

2. 选择`插入 > 更多分隔符 > 手动分隔符`，选分页符，再在样式列表中选**横向**。

![默认 · 指定样式分页 · 指定样式分页](./assets/writer-page-styles.svg)

3. 在末尾再插入指定**默认页面样式**的分页符。普通 `⌘Return`（`Ctrl+Enter`）分页不会显式指定新样式。

4. 若首页只出现一次，编辑**首页**，将**下一个样式**设为正文页面样式。后续样式为自身时版式会一直延续。
