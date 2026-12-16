---
name: acrobat-named-destinations
title: "Link rectangles and named destinations"
description: "Bind a clickable area or an external URL to a stable named view in another PDF."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Link", "Destinations", "Go to a page view", "nameddest"]
sources:
  - title: "Add links to PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/use-links-and-attachments/link-web-pages.html"
  - title: "Manage link destinations"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/use-links-and-attachments/manage-destinations.html"
  - title: "Create a URL to open a PDF file at a specific page"
    url: "https://helpx.adobe.com/acrobat/kb/link-html-pdf-page-acrobat.html"
---

# Link rectangles and named destinations

Bind a clickable area or an external URL to a stable named view in another PDF.

1. In the target PDF open `View > Show/Hide > Side panels > Destinations` (Windows begin in **Menu**). Position the page, set zoom and choose **Create new Destination**. Name it `Summary` and save.

2. In the source choose `Edit > More > Link > Add or edit a link` under **Add content**. Draw the hit rectangle. **Link Type** and **Highlight Style** govern the border and click feedback even over existing artwork.

![Link rectangle → Go to a page view · Named view → Summary · URL fragment → #nameddest=Summary](./assets/named-destinations.svg)

3. Choose **Go to a page view > Next**, switch to the destination PDF, double-click the named entry and finish with **Set link** if prompted. For a URL use **Open a web page**. **Custom link** exposes further actions.

4. Append `#nameddest=Summary` to an HTTPS PDF URL for compatible viewers. Adobe also documents the short form `#Summary`. `#page=4` follows physical position. To change a named view, navigate there and right-click its entry > **Set Destination**, retaining its name.
