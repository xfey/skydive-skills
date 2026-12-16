---
name: wps-office-writer-page-numbers
title: "Page number formats and restarts"
description: "Separate a hidden cover number from a true numbering restart."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Page Number", "Hidden cover", "Restart", "Continue"]
sources:
  - title: "WPS Docs for Mac Page Number Feature Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063667272175618-wps-docs-for-mac-page-number-feature-guide"
  - title: "WPS Docs Page Number Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742037227687937-wps-docs-page-number-feature-user-guide"
  - title: "WPS Docs Header and Footer Feature Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742036967641090-wps-docs-header-and-footer-feature-guide"
---

# Page number formats and restarts

In Writer open `Insert > Page Number`. Choose a position, double-click the footer and select the number field. On Mac choose **Format Page Number**.

1. Choose Roman numerals for front matter. Changing the number style preserves the underlying count.

2. **Different First Page** can hide the cover’s field but still counts the page. For a new sequence insert a next-page section break before the body.

![Hidden cover · Restart · Continue](./assets/writer-page-numbers.svg)

3. Unlink the body footer from the preceding section. Set Arabic numerals and starting value 1 for this section. **This page and forward** extends the scope beyond it.

4. For a later landscape section continue numbering if only the layout changes. Double-click the body to exit header editing.
