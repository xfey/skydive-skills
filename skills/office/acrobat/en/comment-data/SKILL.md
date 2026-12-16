---
name: acrobat-comment-data
title: "Exchange comment data in FDF and XFDF"
description: "Transfer all annotations or an explicit subset onto the same PDF revision."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Comments", "Import Data File", "FDF", "XFDF"]
sources:
  - title: "View comments"
    url: "https://helpx.adobe.com/acrobat/desktop/share-and-review-documents/manage-reviews/view-comments.html"
  - title: "Find comments"
    url: "https://helpx.adobe.com/acrobat/desktop/share-and-review-documents/manage-reviews/find-comments.html"
---

# Exchange comment data in FDF and XFDF

Transfer all annotations or an explicit subset onto the same PDF revision.

1. Open `Comments > Options > Export All To Data File` for the annotation set. To send only certain threads, select their rows with `⌘` (Windows `Ctrl`) and choose **Export Selected To Data File**.

2. Choose **FDF** for Acrobat forms data format or **XFDF** for its XML representation where offered. These files carry annotation records and placement information. Supply the underlying PDF separately.

![Review PDF → Pages + comments · FDF / XFDF → Comment data · Matching PDF → Marks at coordinates](./assets/comment-data.svg)

3. Open the matching PDF in Acrobat and choose **Comments > Options > Import Data File**. Select the data file and open it. The similarly named command in Prepare a form targets field values.

4. Expand an imported thread and click its list entry to locate the mark. Inserted pages or changed page boxes can displace coordinate-based notes. Save the receiving PDF to retain the merged comments.
