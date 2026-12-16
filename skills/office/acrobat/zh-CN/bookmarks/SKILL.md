---
name: acrobat-bookmarks
title: "书签层次、目标与承前缩放"
description: "从标签生成书签，控制每个条目跳转的视图及附加操作。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["书签", "设置书签目标", "承前缩放", "操作"]
sources:
  - title: "PDF 中的页面缩略图和书签"
    url: "https://helpx.adobe.com/cn/acrobat/using/page-thumbnails-bookmarks-pdfs.html"
  - title: "向 PDF 元素添加操作"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/apply-pdf-actions/add-actions.html"
---

# 书签层次、目标与承前缩放

从标签生成书签，控制每个条目跳转的视图及附加操作。

1. 在**书签**侧面板选`选项 > 从结构新建书签`，选择 H1、H2 等标题结构元素。此命令需要带标签的 PDF。单条书签可选中文字后按 `⌘B`（Windows `Ctrl+B`）。

2. 拖书签图标到父项上可嵌套。放在条目间的插入线上可建立同级条目。拖动时观察缩进。移动书签不会改变页面顺序。

![H1 → 1   概览 · H2 → 1.1   范围 · H2 → 1.2   术语](./assets/bookmarks.svg)

3. 选中条目，导航到目标页，平移并调倍率。选**选项 > 设置书签目标**并确认。单改名称会沿用旧目标。

4. 在**设置默认书签缩放级别**选**承前缩放**，新跳转沿用读者当前倍率。已有条目打开**属性 > 操作**，编辑跳页动作或用**选择操作 > 添加**加入新动作，再用**向上**和**向下**调整执行顺序。
