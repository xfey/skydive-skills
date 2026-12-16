---
name: wps-office-pdf-page-organizer
title: "Page insertion, replacement and deletion"
description: "Change the page sequence while distinguishing source and destination ranges."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Insert", "Replace", "Delete"]
sources:
  - title: "Guide to Inserting or Deleting Pages in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-page-design/2082272371467956225-guide-to-inserting-or-deleting-pages-in-wps-pdf-for-mac"
  - title: "Guide to Importing or Deleting Pages in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-page-design/2080534348494557186-guide-to-importing-or-deleting-pages-in-wps-pdf"
  - title: "Guide to Using Replace Page Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-page-design/2082017711786512386-guide-to-using-replace-page-feature-in-wps-pdf-for-mac"
  - title: "Guide to Using Replace Page Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-page-design/2080534350969196545-guide-to-using-replace-page-feature-in-wps-pdf"
---

# Page insertion, replacement and deletion

In WPS PDF open `Page > Import Pages` and choose a source type. The import menu accepts PDF, Office files, images and text where supported.

1. Choose the insertion point in the thumbnail list and select the source file. Adding pages shifts later physical page numbers.

2. To swap content choose `Page > Replace Pages`, open the source file and specify the pages in the receiving document and replacement range.

![Insert · Replace · Delete](./assets/pdf-page-organizer.svg)

3. Use equal-sized ranges to preserve page count. Confirm the replacement. Recheck destinations for bookmarks or links that pointed into the changed block.

4. Use **Delete Pages** for an explicit range. **Delete Blank Pages** detects empty sheets, including intentional spacers in duplex layouts.
