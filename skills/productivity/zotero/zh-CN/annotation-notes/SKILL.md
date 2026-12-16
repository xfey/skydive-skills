---
name: zotero-annotation-notes
title: "提取注释并回到原文位置"
description: "生成子笔记或多来源笔记，分别跳回原文位置和文库记录。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["通过注释添加笔记", "在页面显示", "显示条目"]
sources:
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero · Notes"
    url: "https://www.zotero.org/support/notes"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 提取注释并回到原文位置

在文库中右击一个上级条目，选择**通过注释添加笔记**，Zotero 会将附件中的注释汇集成子笔记。

1. 多选上级条目后选**通过注释创建笔记**，可生成一份独立笔记。只提取当前 PDF 时，在阅读器用**笔记 > + > 通过注释添加条目笔记**。

2. 要追加部分摘录，先打开目标笔记。将注释卡片拖至插入点，或右击选中的注释并选**添加笔记**。

![一个上级条目 → 子笔记 · 多个上级条目 → 独立笔记 · 摘录 → 原文位置](./assets/annotation-notes.svg)

3. 点击笔记中的摘录并选**在页面显示**，可重新打开附件定位到原注释。点击旁边的引注选**显示条目**，则定位到文库记录。

4. 用 **… > 显示注释颜色**恢复原标记颜色。**隐藏注释引注**只改变显示状态，可用**显示注释引注**恢复。
