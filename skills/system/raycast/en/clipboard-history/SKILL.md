---
name: raycast-clipboard-history
title: "Filter, pin and paste clipboard entries"
description: "Find a previous copy by type and choose whether to insert it or restore it to the clipboard."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Clipboard History", "Pin Entry", "Copy to Clipboard", "⌘P"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
  - title: "Action Panel · Raycast Manual"
    url: "https://manual.raycast.com/action-panel"
---

# Filter, pin and paste clipboard entries

Find a previous copy by type and choose whether to insert it or restore it to the clipboard.

1. Focus the destination field, then run **Clipboard History**. Search by name or type a distinctive part of the copied text.

2. Press `⌘P` to filter by **Text**, **Images**, **Files**, **Links**, **Emails** or **Colors**. Several files copied together share one entry.

3. Use `⌘E` for **Rename Entry** to add a searchable name. `⌘.` toggles **Pin Entry** for repeated access. To turn a reusable entry into a template, choose **Save as Snippet** from `⌘K`.

![⌘P → Filter by content type · ↩ → Paste into active app · ⌘↩ → Copy for later](./assets/diagram.svg)

4. With **Paste to Active App** primary, `↩` inserts the selected entry at the original insertion point.

5. Press `⌘↩` for **Copy to Clipboard**. Use this when you still need to choose the destination for `⌘V`.

6. To make copying the default, open **Settings → Clipboard History**, expand the command and change **Primary Action**. Check `⌘K` for the current mapping.
