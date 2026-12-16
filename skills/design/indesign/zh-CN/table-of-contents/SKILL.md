---
name: indesign-table-of-contents
title: "目录样式、嵌套层级与页码"
description: "将标题样式映射为目录条目，设置导航层级并重新生成页码。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["目录", "目录样式", "条目样式", "PDF 书签"]
sources:
  - title: "生成和维护目录"
    url: "https://helpx.adobe.com/cn/indesign/desktop/indexes-and-references/add-a-table-of-contents/generate-maintain-tocs.html"
  - title: "自定义目录样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/indexes-and-references/add-a-table-of-contents/customize-toc-style.html"
  - title: "为目录添加交互性"
    url: "https://helpx.adobe.com/cn/indesign/desktop/indexes-and-references/add-a-table-of-contents/add-interactivity-to-tocs.html"
---

# 目录样式、嵌套层级与页码

来源样式决定收录哪些段落，条目样式控制生成的目录文章外观。

1. **收录**　打开 `版面 > 目录样式 > 新建`。把标题样式从其他样式移至包含段落样式，为每个来源分别指定条目样式。

2. **嵌套**　选**更多选项**。主条目设为层级 1，子条目设为层级 2。开启创建 PDF 书签用于导航。可见缩进在各条目样式中单独设置。

![来源段落 · 按标题样式收录 · 生成目录 · 层级、前导符和页码](./assets/table-of-contents.svg)

3. **页码**　选条目之后，在条目与页码之间输入 `^t`。条目样式中设右对齐制表位和前导符。选择无页码可隐藏当前层级的页码。

4. **生成**　执行 `版面 > 目录`，选择样式，按需勾选包含书籍文档。将目录放入独立串接。修改后选中目录，执行 `版面 > 更新目录`。更新会覆盖手动改动。
