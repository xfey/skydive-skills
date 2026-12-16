---
name: macos-preview-flatten-pdf
title: "Editable PDF export and flattened print copies"
description: "Keep annotations adjustable or fix the visible marks and field values in a separate copy."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Export as PDF", "Save as PDF", "Show Notes"]
sources:
  - title: "Annotate a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-a-pdf-prvw11580/mac"
  - title: "Print PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/print-pdfs-and-images-prvw15175/mac"
  - title: "Fill out and sign PDF forms · Apple Support"
    url: "https://support.apple.com/guide/preview/fill-out-and-sign-pdf-forms-prvw35725/mac"
---

# Editable PDF export and flattened print copies

Keep annotations adjustable or fix the visible marks and field values in a separate copy.

1. `File > Save` (`⌘S`) preserves editable Preview annotations in a PDF. Use `File > Export` with PDF as the format for a separately named copy.

2. `File > Export as PDF` also keeps PDF annotations editable. A recipient may still move a text box or placed signature.

3. For a flattened copy, choose `File > Print` (`⌘P`). Set the page range and paper size. Under **Preview**, turn on **Show Notes** to include visible notes.

![Original · Field  /  Export · Editable  /  Print · Fixed value](./assets/diagram.svg)

4. Check the preview for clipped edges and missing values. Choose `PDF > Save as PDF` in the print dialog and give the result a different name.

5. The output flattens printed annotations and form values. Interactive fields, links and the original outline may be lost. Keep the editable source for revisions.

6. Page text can remain selectable after printing. For confidential passages use `Tools > Redact` before producing the print copy.
