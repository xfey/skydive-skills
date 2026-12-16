---
name: zotero-quick-copy
title: "快速复制快捷键与网站专属格式"
description: "复制引注、排版后的参考文献或 BibTeX，并为笔记单独设置 Markdown 格式。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["快速复制", "条目格式", "笔记格式", "网站专属设置"]
sources:
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Export"
    url: "https://www.zotero.org/support/preferences/export"
  - title: "Zotero · Creating Bibliographies"
    url: "https://www.zotero.org/support/creating_bibliographies"
  - title: "Zotero 8 · zh-CN · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/preferences.dtd"
---

# 快速复制快捷键与网站专属格式

在**设置 > 导出 > 快速复制**的**条目格式**中设默认输出。排版后的文献选**参考文献样式**下的 CSL 样式，结构化记录选**导出格式**下的 BibTeX。

1. 选中文库记录，按 `⇧⌘C`（`Ctrl+Shift+C`）或拖进文本区。选样式得到完整参考文献，选导出器得到原始数据。

2. 使用 CSL 样式时，按 `⇧⌘A`（`Ctrl+Shift+A`）或按住 `Shift` 拖动可复制文内引注或注释。粘贴结果为静态内容。

![⇧⌘C / Ctrl+Shift+C → 文献或数据 · ⇧⌘A / Ctrl+Shift+A → CSL 引注 · 拖放笔记 → Markdown / HTML](./assets/quick-copy.svg)

3. **笔记格式**单独控制笔记行。纯文本工作流选 Markdown，支持排版的目标选**富文本/HTML**。**复制为 HTML**可让引文输出带有 HTML 标记。

4. 在**网站专属设置**下点 **+**，填写**域/路径**并选择**格式**。Connector 识别的活动网页匹配时，该规则覆盖默认格式。
