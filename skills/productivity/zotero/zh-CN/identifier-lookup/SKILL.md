---
name: zotero-identifier-lookup
title: "通过标识符批量添加条目"
description: "批量解析 DOI、ISBN、PMID 和 arXiv ID，给已有记录挂接 PDF，避免重复建条目。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["通过标识符添加条目", "DOI", "ISBN", "PMID", "arXiv"]
sources:
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero 8 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.dtd"
---

# 通过标识符批量添加条目

选中目标分类，点条目列表上方的魔杖**通过标识符添加条目**。也可用**文件 > 根据标识符新增...**。

1. 粘贴 DOI、ISBN、PubMed ID（PMID）、arXiv ID 或 ADS 条码，按 `Return`（`Enter`）检索出版物。

2. 多条标识符可用空格、逗号或换行分隔。每行一个便于排查失败项，在展开的输入框中点**搜索**。

![DOI → Crossref 等注册机构 · ISBN → 图书馆目录 · PMID → PubMed](./assets/identifier-lookup.svg)

3. 检索成功后生成文献条目。按 ISBN 添加时核对版次，预印本核对版本。能否附加 PDF 取决于全文是否可用。

4. 若文库已有独立 PDF，右击它选**创建上级条目…**，输入一个标识符。已有文献记录时直接把 PDF 拖到该记录上。
