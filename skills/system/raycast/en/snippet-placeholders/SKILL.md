---
name: raycast-snippet-placeholders
title: "Fill snippets with live values and arguments"
description: "Combine a date stamp, clipboard text, named inputs and a single caret position."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Snippet Text", "Dynamic Placeholders", "Clipboard", "Cursor"]
sources:
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
---

# Fill snippets with live values and arguments

Combine a date stamp, clipboard text, named inputs and a single caret position.

1. In **Create Snippet → Snippet Text**, type `{date} {time} — {clipboard}`. Expansion uses the current clock and latest copied text.

2. Use `{date format="yyyy-MM-dd" offset="+2d"}` for two days ahead. In offsets, `M` means months and `m` means minutes.

3. Insert `{cursor}` once, for example `({cursor})`. After the snippet is pasted, typing continues inside the parentheses.

![{date} {time} → Clock at expansion · {clipboard} → Last copied text · ({cursor}) → Type between parentheses](./assets/diagram.svg)

4. Add `{argument name="topic"}` and run the snippet from **Search Snippets** to fill it. Repeated names share one input. Up to three distinct inputs are available.

5. Use `{argument name="tone" default="neutral"}` for an optional field. `{clipboard | trim}` strips outer whitespace.

6. `{selection}` reads highlighted text in **AI Commands** and **Quicklinks**. In a snippet, copy the selection first and insert `{clipboard}`.
