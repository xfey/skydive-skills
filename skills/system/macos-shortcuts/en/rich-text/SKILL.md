---
name: macos-shortcuts-rich-text
title: "Make Rich Text from Markdown or HTML"
description: "Render markup and keep formatting when passing the result to another app."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Markdown", "HTML", "Rich Text"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "What’s new in Shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/101583"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
---

# Make Rich Text from Markdown or HTML

Render markup and keep formatting when passing the result to another app.

1. Add **Text** and enter Markdown such as `**Title**`. Place variables where the dynamic content should appear.

2. Search for **Make Rich Text from Markdown** and select the text token. Use **Quick Look** to see the rendered emphasis and links.

3. For an HTML string such as `<b>Title</b>`, use **Make Rich Text from HTML** directly. A URL string alone supplies no HTML markup.

![Markdown — Title · HTML — Title · Rich Text — Bold title](./assets/diagram.svg)

4. Send the rich text token directly to **Copy to Clipboard** or a rich text field. An intervening plain **Text** action can flatten formatting.

5. To obtain markup again use **Make HTML from Rich Text**. Generated HTML describes the rendered styles and can differ from the original source.
