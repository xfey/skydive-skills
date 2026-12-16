---
name: acrobat-preflight-standards
title: "Preflight verification for PDF/X and PDF/A"
description: "Select an exact conformance profile, inspect failures and distinguish analysis from conversion."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Preflight", "PDF/X-1a", "PDF/X-4", "PDF/A-1b", "PDF/A-2b"]
sources:
  - title: "Preflight profiles (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/preflight-profiles-acrobat-pro.html"
  - title: "Viewing preflight results, objects, and resources (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/viewing-preflight-results-objects-resources.html"
  - title: "Make PDFs print-ready with Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/print-documents/set-up-and-print-pdfs/print-ready.html"
---

# Preflight verification for PDF/X and PDF/A

Select an exact conformance profile, inspect failures and distinguish analysis from conversion.

1. Choose `All tools > Use print production > Preflight > Profiles`. Search for the exact standard and choose a verification profile. Switch libraries if only **Essentials** is visible. **Analyze** checks without applying corrections. A filled gray wrench marks a profile with fixups.

2. For press output **PDF/X-1a** expects process CMYK or gray and spots with flattened transparency. **PDF/X-4** permits color-managed RGB and live transparency. Check the output intent against the intended press.

![PDF/X-1a → CMYK + spots · PDF/X-4 → Live transparency · PDF/A-1b · 2b → Visual preservation](./assets/preflight-standards.svg)

3. For archives **PDF/A-1b** and **PDF/A-2b** preserve visual reproduction. Both require embedded fonts for rendered text and disallow encryption. Level 2 permits transparency. The b level does not certify logical reading order.

4. Expand **Results**, distinguish errors from warnings and double-click an occurrence to highlight it. **Show in Snap** isolates the object. For conversion use the matching conversion profile on a copy, then verify again against the original target.
