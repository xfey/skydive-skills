---
name: acrobat-document-metadata
title: "文档属性与 XMP 模板"
description: "区分自定义名称和值、追加元数据模板以及替换现有元数据。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["文档属性", "XMP", "自定义", "其他元数据"]
sources:
  - title: "文档属性和元数据概述"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-pdf-properties/pdf-properties.html"
  - title: "创建文档属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-pdf-properties/create-properties.html"
  - title: "编辑文档元数据"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-pdf-properties/edit-metadata.html"
---

# 文档属性与 XMP 模板

区分自定义名称和值、追加元数据模板以及替换现有元数据。

1. 按 `⌘D`（Windows `Ctrl+D`）打开**文档属性 > 描述**，修改标题、作者、主题和关键词。元数据标题可与页上标题、文件名不同。

2. 在**自定义**输入**名称**及**值**，点**添加**。要改已有属性，选中该行编辑名称和值。**删除**只移除所选属性，页面内容不变。

![描述 → 标题与作者 · 自定义 → 版次 → 2 · 其他元数据 → XMP 模板](./assets/document-metadata.svg)

3. 打开**描述 > 其他元数据 > 高级**查看架构。批量替换前用**保存**写出可复用的 XMP 文件，单独导出元数据。

4. 选**追加**加入已保存的信息，或选**替换**用传入元数据覆盖现有信息。选模板并点**打开**，确认后保存 PDF。复用模板时留意沿用的作者和权利信息。
