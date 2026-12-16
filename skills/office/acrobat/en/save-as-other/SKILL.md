---
name: acrobat-save-as-other
title: "Save As Other for optimization, PDF/A and PDF/X"
description: "Choose a delivery format by compatibility, file-size controls or required conformance."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Save as Other", "Reduced Size PDF", "Optimized PDF", "PDF/A", "PDF/X"]
sources:
  - title: "Reduce PDF file size"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/reduce-file-size.html"
  - title: "Reduce PDF file size with advanced options"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/advance-size-reduction.html"
  - title: "Make PDFs print-ready with Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/print-documents/set-up-and-print-pdfs/print-ready.html"
---

# Save As Other for optimization, PDF/A and PDF/X

Choose a delivery format by compatibility, file-size controls or required conformance.

1. Open `File > Save as Other` (Windows `Menu > Save as Other`). Choose **Reduced Size PDF** for a compatibility-driven pass. **Make compatible with** sets the oldest intended viewer. Use **Apply to Multiple Files** for shared settings.

2. Choose **Optimized PDF** for **Audit space usage**, per-image compression, fonts and cleanup. Save another file. A smaller result can discard information needed by interactive or accessible PDFs.

![Reduced Size → Compatibility · Optimized → Object settings · PDF/A · PDF/X → Archive · press](./assets/save-as-other.svg)

3. For **Archivable PDF (PDF/A)** choose the required profile in Settings or use `All tools > Use print production > Preflight` and a PDF/A conversion profile. Choose the precise part and level, such as PDF/A-2b. Encryption is incompatible with PDF/A.

4. Choose **Press-ready PDF (PDF/X) > Settings** and match the printer’s standard and output intent. Save and run the corresponding verification profile. A conversion cannot restore detail missing in a low-resolution original.
