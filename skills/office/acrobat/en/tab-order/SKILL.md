---
name: acrobat-tab-order
title: "Field tab order and page structure"
description: "Switch between row, column, tag order and explicit keyboard navigation."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Tab order", "Show tab numbers", "Document structure"]
sources:
  - title: "Set form field navigation"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/customize-form-fields/set-navigation.html"
  - title: "Page thumbnails and bookmarks in PDFs"
    url: "https://helpx.adobe.com/acrobat/using/page-thumbnails-bookmarks-pdfs.html"
---

# Field tab order and page structure

Switch between row, column, tag order and explicit keyboard navigation.

1. Open `All tools > Prepare a form`. In **Fields** choose **Sort By > Tab order**, then **Options > Show tab numbers**. Numbers on the page expose the actual focus sequence.

2. **Order tabs by row** traverses each row before descending. **Order tabs by column** completes a vertical run first. Misaligned field bounds can send a field to the next row.

![By row → A → B → C → D · By column → A → C → B → D · Manual → A → D → B → C](./assets/tab-order.svg)

3. Choose **Order tabs manually**, then drag entries within the Fields list for that page. This changes keyboard order without moving rectangles. Use **Order tabs by structure** when tags already express the correct flow.

4. For tagged pages also inspect **Page properties > Tab Order > Use Document Structure** on thumbnails. Test **Preview** with `Tab` and `Shift+Tab`. Reordering focus leaves calculation order unchanged.
