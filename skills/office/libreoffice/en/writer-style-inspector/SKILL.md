---
name: libreoffice-writer-style-inspector
title: "Style Inspector and formatting overrides"
description: "Trace a Writer property to an inherited style or a local override."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Style Inspector", "Inheritance", "Direct Formatting"]
sources:
  - title: "Style Inspector"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/style_inspector.html"
  - title: "Updating Styles From Selections"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/stylist_update.html"
---

# Style Inspector and formatting overrides

Put the caret in the affected text and open **Style Inspector** on the `View > Sidebar` strip.

1. Expand the paragraph hierarchy. Parent entries supply defaults until a more specific style overrides them.

2. Inspect the character style separately. Greyed properties have been superseded. Compare the same attribute at a second caret position.

![Parent style · Character style · Direct formatting](./assets/writer-style-inspector.svg)

3. The direct formatting groups expose local exceptions. Select a run and use `Format > Clear Direct Formatting` to reveal its underlying styles.

4. To revise every occurrence, edit the named style in **Styles**. The inspector itself is read-only.
