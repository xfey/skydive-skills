---
name: pages-merge-output
title: "Preview records and split merged output"
description: "Inspect substitutions and separate individual copies from Pages’ combined document."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Mail Merge", "Populate With", "Preview", "PDF"]
sources:
  - title: "Populate and create customized documents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/populate-and-create-customized-documents-tane1871866b/16.0/mac/1.0"
  - title: "Add, change, or delete a source file in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/add-change-delete-a-source-file-pages-mac-tanff6015832/14.2/mac/1.0"
  - title: "Print a document or envelope in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/print-a-document-or-envelope-tan0b239532d/14.4/mac/1.0"
---

# Preview records and split merged output

Inspect substitutions and separate individual copies from Pages’ combined document.

1. Open the file containing merge fields and choose `Document > Mail Merge > Merge`. In a word-processing file use the **Document** tab. Choose the Contacts group or the Numbers source for the batch.

2. Review **Populate With** for each field and click **Preview**. Use the arrows to move between records. Long addresses and blank fields may produce different line and page counts.

3. Preview is read-only. Click **Close**, fix values in Contacts or Numbers and reselect a changed spreadsheet. Change the field mapping in Pages if the wrong column appears.

![Records — Three rows · Preview — One record · Merge — One document](./assets/diagram.svg)

4. Click **Merge** at the lower right. Pages builds **one new document** containing all versions. Recipient data becomes ordinary content. Only sender fields remain merge fields. Retain the original for future batches.

5. For individual PDFs, identify each record’s actual pages in the merged result. Use `File > Print > Pages > Range`, then `PDF > Save as PDF` for each range. Merge itself offers no per-record file switch.
