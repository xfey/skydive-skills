---
name: acrobat-custom-commands
title: "自定义命令与可复用工具设置"
description: "为当前 PDF 保存单项命令设置，分别维护不同参数版本。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["自定义命令", "使用指引式操作", "命令选项"]
sources:
  - title: "使用指引式操作 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/action-wizard-acrobat-pro.html"
  - title: "向 PDF 中添加水印"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/add-backgrounds-and-watermarks/add-watermarks.html"
---

# 自定义命令与可复用工具设置

为当前 PDF 保存单项命令设置，分别维护不同参数版本。

1. 选`所有工具 > 使用指引式操作 > 自定义命令 > 新建自定义命令`。在左侧选水印、页眉和页脚等可用命令。命令作用于当前文档。

2. 用标签和工具提示说明输出效果。点**命令选项**设置参数，例如文字水印的旋转与不透明度，确认工具对话框。

![命令 → 水印 · 选项 → 45° · 25% · 范围 → 当前 PDF](./assets/custom-commands.svg)

3. 设置运行时是否显示该命令的选项。页段常变可显示选项，固定参数则可隐藏。点**确定**，在**自定义命令**下点新名称执行。

4. 用**添加和管理 > 自定义命令 > 管理自定义命令**复制变体、排序、导入或导出。多步骤或整个 PDF 文件夹用**动作 > 新建动作**。
