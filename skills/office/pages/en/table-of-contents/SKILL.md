---
name: pages-table-of-contents
title: "Table of contents scope and PDF navigation"
description: "Map paragraph styles into navigable levels and choose the range for each printed contents list."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Table of Contents", "Section", "To Next Occurrence", "PDF"]
sources:
  - title: "Create a table of contents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/table-of-contents-tan5b8c588d6/mac"
  - title: "Convert to Word, PDF, or another file format in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/export-to-word-pdf-or-another-file-format-tance1161f26/14.4/mac/1.0"
---

# Table of contents scope and PDF navigation

Map paragraph styles into navigable levels and choose the range for each printed contents list.

1. Apply paragraph styles to headings. The table updates automatically when you edit them. In `View > Table of Contents > Edit`, check the styles to collect. Use the indent and outdent buttons beside each style to set its level.

2. In word processing, place the cursor in the body and click **Insert Table of Contents** at the bottom of the sidebar for the entire document. Page layout supports sidebar navigation only.

3. Use the menu bar’s `Insert > Table of Contents > Section` for the current section, or **To Next Occurrence** for entries between this TOC and the next one. The toolbar Insert button lacks these commands.

![Document — All sections · Section — Current section · To Next Occurrence — Between two lists](./assets/diagram.svg)

4. Select the inserted list and choose `Format > Table of Contents > Customize Styles` to maintain separate style choices. Restoring agreement with the sidebar is manual. Use `Text > Tabs > Leader` for dots before page numbers.

5. PDF and EPUB readers can expose the generated outline as navigation or PDF bookmarks. Fix missing entries at the source heading style and sidebar level. Manually typed lists supply no outline hierarchy.
