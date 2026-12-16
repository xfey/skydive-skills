---
name: acrobat-form-flattening
title: "Flatten fields, annotations or printed appearances"
description: "Compare Optimizer, a Preflight fixup and print output before making a static copy."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Flatten form fields", "Preflight", "PDF Optimizer", "Print"]
sources:
  - title: "PDF optimizer settings"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
  - title: "Correcting problem areas with the Preflight tool (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "Print PDF forms"
    url: "https://helpx.adobe.com/acrobat/desktop/work-with-pdf-forms/share-forms/print-forms.html"
---

# Flatten fields, annotations or printed appearances

Compare Optimizer, a Preflight fixup and print output before making a static copy.

1. Use `File > Save as Other > Optimized PDF` (Windows start in **Menu**). In **Discard Objects** select **Flatten form fields**. Disable unrelated optimizations and save another file. The field appearance becomes page content.

2. **Discard all comments, forms and multimedia** under **Discard User Data** deletes those objects and can lose the entered values. Keep the editable original for later changes or data export.

![Optimizer → Fields → page · Preflight → Fields + annotations · Print → Printable content](./assets/form-flattening.svg)

3. For a wider scope open `All tools > Use print production > Preflight`. In **Single fixups** search for `flatten`, read whether annotations and form fields are both included, then run **Fix** on a copy. Transparency flattening has a different scope.

4. For print use `⌘P` (Windows `Ctrl+P`) > **Comments & Forms > Document** for pages and values, or **Document and Markups** for comments too. A PDF printer where available can lose links, tags and signature validity. **Form Fields only** omits the page.
