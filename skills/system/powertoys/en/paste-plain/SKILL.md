---
name: powertoys-paste-plain
title: "Paste plain text from the clipboard or selection"
description: "Strip rich formatting directly or choose an earlier item in Advanced Paste."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Advanced Paste", "Paste as Plain Text", "Clipboard history"]
sources:
  - title: "Advanced Paste · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/advanced-paste"
---

# Paste plain text from the clipboard or selection

Strip rich formatting directly or choose an earlier item in Advanced Paste.

1. Go to **PowerToys Settings > Advanced Paste > Actions > Paste as plain text directly**. The default is **Win+Ctrl+Alt+V**.

2. Copy formatted text, focus the destination and press that shortcut. Fonts, color and hyperlink formatting drop away. The receiving field supplies the style.

3. Press **Win+Shift+V** to open the chooser. Enable **Show a preview of the current clipboard content** to see the source above the actions.

![Source — Rich text → Direct paste — Win+Ctrl+Alt+V → Result — Plain text](./assets/diagram.svg)

4. Enable **Access Clipboard History** to choose an earlier item and apply **Paste as Plain Text** to it. Enable Windows clipboard history with **Win+V** if needed.

5. **Use selected text for all hotkeys** first tries to copy the selection. With nothing selected it falls back to the clipboard. Leave it off to preserve the copied source when replacing selected text.
