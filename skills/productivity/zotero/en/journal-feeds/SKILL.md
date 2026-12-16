---
name: zotero-journal-feeds
title: "RSS and Atom subscriptions for journal monitoring"
description: "Set refresh and retention intervals, triage unread entries and save papers into a chosen library."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["New Feed", "RSS", "Atom", "OPML"]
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
  - title: "Zotero 8 · en-US · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.dtd"
---

# RSS and Atom subscriptions for journal monitoring

In 8 choose **File > New Feed > From URL…**. In 7 use **File > New Library > New Feed > From URL…**. Paste the journal’s RSS or Atom feed address. Once recognized, edit the title and choose **Save**.

1. Use **From OPML…** for a list of subscriptions. This imports feed locations so Zotero can fetch current entries.

2. **Advanced Options** sets a refresh interval in hours and separate retention periods in days for read and unread entries. Expiration affects the feed list.

![Feed URL → One subscription · OPML → Subscription list · ⇧⌘S / Ctrl+Shift+S → Library record](./assets/journal-feeds.svg)

3. Select a feed in the left pane. Bold entries are unread. Press the grave accent key to toggle the selected entry or `⇧⌘R` (`Ctrl+Shift+R`) to mark the entire feed as read.

4. Choose a destination from the save button’s arrow. Press `⇧⌘S` (`Ctrl+Shift+S`) to save the selected entry as a library item that survives feed cleanup.
