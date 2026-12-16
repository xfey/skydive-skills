---
name: libreoffice-writer-cross-references
title: "Cross-reference targets and field results"
description: "Point to headings, bookmarks or named ranges of text and display different results."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Cross-reference", "Bookmark", "Set Reference"]
sources:
  - title: "Inserting Cross-References"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/references.html"
  - title: "Cross-references"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/04090002.html"
---

# Cross-reference targets and field results

Choose `Insert > Cross-reference` at the citation point. The type filters the list of available targets.

1. Choose a heading or bookmark directly. To create a custom target first select its text, choose **Set Reference**, supply a unique name and insert.

2. Return to the citation and use **Insert Reference** for that named target. Pick the desired entry from the list.

![Heading · Text · Page](./assets/writer-cross-references.svg)

3. The result format can return the target text, its page or relative position. Numbered headings also support contextual numbering.

4. Use `Tools > Update > Fields` (`F9`) after pagination changes. If a target was deleted, edit the reference and select a surviving target.
