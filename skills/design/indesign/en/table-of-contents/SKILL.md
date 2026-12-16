---
name: indesign-table-of-contents
title: "TOC styles, nested levels and page numbers"
description: "Map heading styles to formatted entries, define navigation depth and regenerate page references."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Table of Contents", "TOC Styles", "Entry Style", "PDF Bookmarks"]
sources:
  - title: "Generate and maintain a table of contents"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/add-a-table-of-contents/generate-maintain-tocs.html"
  - title: "Customize table of contents style"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/add-a-table-of-contents/customize-toc-style.html"
  - title: "Add interactivity to a table of contents"
    url: "https://helpx.adobe.com/indesign/desktop/indexes-and-references/add-a-table-of-contents/add-interactivity-to-tocs.html"
---

# TOC styles, nested levels and page numbers

Source styles identify paragraphs to collect. Entry styles control the appearance of the generated story.

1. **Collect.** Open `Layout > Table of Contents Styles > New`. Move heading styles from Other Styles to Include Paragraph Styles. Assign a separate Entry Style for each source style.

2. **Nest.** Choose **More Options**. Set Level 1 for major entries and Level 2 for children. Enable Create PDF Bookmarks for navigation. Set visual indentation in each entry style independently.

![Source paragraphs · Heading style selects entries · Generated contents · Levels, leaders and page numbers](./assets/table-of-contents.svg)

3. **Numbers.** Choose After Entry and put `^t` in Between Entry and Number. Define a right-aligned tab and leader in the entry style. No Page Number suppresses numbers for the chosen level.

4. **Generate.** Choose `Layout > Table of Contents`, select the style and optionally Include Book Documents. Place the result in an independent thread. Select it and run `Layout > Update Table of Contents` after edits. Regeneration replaces manual changes.
