---
name: libreoffice-writer-style-import
title: "Import styles and handle name conflicts"
description: "Copy selected style families from a template or another document."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Load Styles", "Templates", "Overwrite"]
sources:
  - title: "Using Styles From Another Document or Template"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/load_styles.html"
  - title: "Updating Styles From Selections"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/stylist_update.html"
---

# Import styles and handle name conflicts

Choose `Styles > Load Styles from Template` in the destination Writer document.

1. Choose a template category and a template, or click **From File** to use an existing document as the source.

2. Select the style families to transfer. Include page styles for page setup and list styles for numbering definitions.

![Template · Style families · Overwrite](./assets/writer-style-import.svg)

3. Enable **Overwrite** to replace same-named definitions. This changes existing content using those names. Leave it clear to preserve local definitions.

4. Open Styles with `⌘T` (`F11`) to apply a newly imported style. Loading definitions does not copy the source text.
