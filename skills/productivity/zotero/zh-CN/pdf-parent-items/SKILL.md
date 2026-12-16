---
name: zotero-pdf-parent-items
title: "检索 PDF 元数据与修正上级条目"
description: "将独立附件变为可引用的文献，撤消错误匹配并重新归入上级条目。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["检索元数据", "创建上级条目", "PDF"]
sources:
  - title: "Zotero · Retrieve PDF Metadata"
    url: "https://www.zotero.org/support/retrieve_pdf_metadata"
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 检索 PDF 元数据与修正上级条目

在条目列表中右击独立 PDF，选择**检索元数据**。启用**设置 > 常规 > 自动检索 PDF 和电子书的元数据**后，文件拖入列表空白处也会触发检索。

1. Zotero 将 PDF 前几页的文字发给检索服务。纯图片扫描件可能没有足够的可识别文字。

2. 匹配成功后生成常规上级条目，文件列在其下。若匹配错误，立即右击新建的上级条目，趁菜单仍可用时选**撤消检索元数据**。

![独立 PDF → 检索元数据 · DOI 或 ISBN → 创建上级条目 · 已有记录 → 拖到条目行](./assets/pdf-parent-items.svg)

3. 未匹配的文件可用**创建上级条目…**输入 DOI 或 ISBN。点**手动录入**可自行选择条目类型并填写字段。

4. 正确的上级条目已存在时，把独立文件拖到该行即可。引用时选上级条目，展开行首箭头可打开附件。
