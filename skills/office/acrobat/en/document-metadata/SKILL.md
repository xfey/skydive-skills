---
name: acrobat-document-metadata
title: "Document properties and XMP templates"
description: "Choose between a custom name-value pair, appending a metadata template and replacing metadata."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Document properties", "XMP", "Custom", "Additional Metadata"]
sources:
  - title: "Document properties and metadata overview"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-pdf-properties/pdf-properties.html"
  - title: "Create document properties"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-pdf-properties/create-properties.html"
  - title: "Edit document metadata"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/edit-pdf-properties/edit-metadata.html"
---

# Document properties and XMP templates

Choose between a custom name-value pair, appending a metadata template and replacing metadata.

1. Press `⌘D` (Windows `Ctrl+D`) for **Document properties > Description**. Edit title, author, subject and keywords. A metadata title can differ from the visible heading and filename.

2. In **Custom** enter **Name** and **Value**, then **Add**. To change an existing property, select its row and edit the pair. **Delete** removes the selected property without editing page content.

![Description → Title · author · Custom → Edition → 2 · Additional Metadata → XMP template](./assets/document-metadata.svg)

3. Open **Description > Additional Metadata > Advanced** to inspect schemas. Use **Save** to write a reusable XMP file before bulk replacement. This exports the metadata independently of the PDF.

4. Choose **Append** to add saved information or **Replace** to substitute the incoming metadata. Select the template, choose **Open**, confirm and save the PDF. Review inherited author and rights values before reusing a template.
