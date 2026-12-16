---
name: zotero-annotation-templates
title: "注释摘录与笔记标题的 HTML 模板"
description: "用三项模板设置控制摘录排版、条件评论与自动生成的笔记标题。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["设置编辑器", "noteTemplates", "highlight", "comment"]
sources:
  - title: "Zotero · Note Templates"
    url: "https://www.zotero.org/support/note_templates"
  - title: "Zotero · Hidden Preferences"
    url: "https://www.zotero.org/support/preferences/hidden_preferences"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
---

# 注释摘录与笔记标题的 HTML 模板

进入**设置 > 高级 > 设置编辑器**，搜索 `extensions.zotero.annotations.noteTemplates.`。编辑前先复制原字符串。

1. `highlight` 默认值为 `<p>{{highlight}} {{citation}} {{comment}}</p>`。保留 `{{citation}}` 可将可用的来源引注带入文字处理软件。

2. 要仅在有评论时另起一段，可写 `<blockquote>{{highlight}}</blockquote><p>{{citation}}</p>{{if comment}}<p>{{comment}}</p>{{endif}}`。

![.title → 标题和日期 · .highlight → 摘录和引注 · .note → 引注和评论](./assets/annotation-templates.svg)

3. `note` 用 `{{citation}}` 和 `{{comment}}` 排版便签。 `title` 控制汇总笔记的标题，如 `<h1>{{title}}<br/>({{date}})</h1>`。

4. 确认字符串后新插入一条注释查看效果。已有笔记内容保持原样。重置改动过的设置项即可恢复内置模板。
