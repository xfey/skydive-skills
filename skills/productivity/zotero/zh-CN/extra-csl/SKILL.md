---
name: zotero-extra-csl
title: "在“其他”中补充 CSL 变量与引用关键词"
description: "补充 DOI 和原出版日期，掌握字段优先级，区分引用关键词和排版后的引文。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "原出版日期", "引用关键词", "CSL"]
sources:
  - title: "Zotero · Zotero Item Types and Fields"
    url: "https://www.zotero.org/support/kb/item_types_and_fields"
  - title: "Zotero · Citation Styles"
    url: "https://www.zotero.org/support/styles"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 在“其他”中补充 CSL 变量与引用关键词

在**信息 > 其他**顶部按 `变量: 值` 每行写一组，自由文本放在下方。界面为中文时键名仍用英文，冒号用半角。

1. 条目类型缺少 DOI 字段时可写 `DOI: 10.1000/182`。有专用字段时优先填在那里，大部分“其他”变量无法覆盖已有字段值。

2. 用 `Original Date: 1886-04-01` 单独记录原出版日期，重印日期留在日期字段。按 ISO 顺序填写，样式调用原出版日期才会显示。

![DOI → 10.1000/182 · Original Date → 1886-04-01 · Citation Key → chen2024](./assets/extra-csl.svg)

3. CSL 的日期和类型覆盖规则较特殊。例如已填**日期**时，`Issued: 2020` 仍可改变引文使用的出版年。

4. 支持的导出器和 Better BibTeX 等工具可识别 `Citation Key: chen2024`。有**引用关键词**专用字段时直接填写。Better BibTeX 的自动生成规则需安装该插件。
