---
name: zotero-journal-feeds
title: "用 RSS 和 Atom 跟踪期刊"
description: "设置刷新和保留期限，筛读未读条目，并将文献保存到指定文库。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["新建订阅", "RSS", "Atom", "OPML"]
sources:
  - title: "Zotero 7.0.30 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/7.0.30/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero 8.0 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Feeds"
    url: "https://www.zotero.org/support/feeds"
  - title: "Zotero · Advanced"
    url: "https://www.zotero.org/support/preferences/advanced"
  - title: "Zotero 8 · zh-CN · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.dtd"
---

# 用 RSS 和 Atom 跟踪期刊

8 中选**文件 > 新建订阅 > 从网址…**，7 中选**文件 > 新建文献库 > 新建订阅 > 从网址…**。粘贴期刊的 RSS 或 Atom 订阅地址。识别后编辑标题并点**保存**。

1. 已有订阅列表时选**从 OPML…**。导入的是订阅源地址，Zotero 会据此获取当前条目。

2. **高级选项**以小时设置刷新间隔，以天分别设置已读和未读条目的保留期。到期清理影响订阅列表。

![订阅网址 → 单个订阅 · OPML → 订阅列表 · ⇧⌘S / Ctrl+Shift+S → 文库条目](./assets/journal-feeds.svg)

3. 在左栏选择订阅。粗体表示未读。按反引号键切换所选条目，按 `⇧⌘R`（`Ctrl+Shift+R`）将整个订阅标为已读。

4. 通过保存按钮的箭头选定目标文库，按 `⇧⌘S`（`Ctrl+Shift+S`）将选中内容保存为文库条目。订阅清理后该记录依然保留。
