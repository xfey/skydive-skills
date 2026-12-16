---
name: indesign-data-merge-fields
title: "数据合并的文本字段、图像路径与预览"
description: "将分隔数据关联到文本和图像占位符，保留版面并刷新数据源。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["数据合并", "CSV", "TSV", "图像字段", "预览"]
sources:
  - title: "数据源文件概述"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/data-source-files-overview.html"
  - title: "添加和编辑数据字段"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/add-and-edit-data-fields.html"
  - title: "更新、移去或替换数据源文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/manage-data-source-files.html"
  - title: "在目标文档中预览记录"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/preview-records-in-the-target-document.html"
---

# 数据合并的文本字段、图像路径与预览

首行定义字段名，此后每行一条记录。字段名以 `@` 开头表示该列存放图像路径。

1. **准备**　保存为逗号分隔的 CSV 或制表符分隔文本（TSV 可存为 .txt）。多语言 CSV 用 UTF-8 编码。字段含逗号或换行时用双引号括起。若旧版将多行值拆成多条记录，可改用每行一个字段。`@image` 列逐行填写可访问的文件路径，可从链接面板复制。

2. **连接**　在 `窗口 > 实用程序 > 数据合并` 选**选择数据源**。图像字段应有图片图标。若电子表格把 @ 当成公式，先将表头设为文本再导出。

![数据源列 · 文本与 @image 路径 · 已绑定字段 · 文本插入点与图形框架](./assets/data-merge-fields.svg)

3. **绑定**　在文本插入点单击字段，或将图像字段拖入图形框架。手打尖括号只会生成普通文字。给真正的占位符套用样式，在内容位置选项设置图像适合方式。

4. **查看**　开启预览并逐条切换。移除空字段的空白行只处理完全空白的行，空格也会阻止删除。外部记录保存后执行更新数据源。
