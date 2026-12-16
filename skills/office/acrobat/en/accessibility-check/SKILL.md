---
name: acrobat-accessibility-check
title: "Accessibility checks and manual review"
description: "Run checks on chosen pages, interpret rule states and repair title and tagging failures."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Prepare for accessibility", "Full Check", "Accessibility Checker"]
sources:
  - title: "Create and verify PDF accessibility (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html"
  - title: "Creating accessible PDFs"
    url: "https://helpx.adobe.com/acrobat/using/creating-accessible-pdfs.html"
  - title: "Use guided actions (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/action-wizard-acrobat-pro.html"
---

# Accessibility checks and manual review

Run checks on chosen pages, interpret rule states and repair title and tagging failures.

1. Choose `All tools > Prepare for accessibility > Check for accessibility`. Older versions call this **Full Check**. For guided preparation look under **Use guided actions** for the accessibility action, formerly **Make Accessible**. Dynamic XFA forms and PDF Portfolios are excluded from that action.

2. In **Accessibility Checker Options** specify page range, report and rule categories, then **Start Checking**. Expand **Failed** items in the right panel. **Explain** describes the rule and **Fix** attempts a supported repair.

![Failed → Repair and rerun · Needs Manual Check → Read in context · Skipped By User → Unchecked rule](./assets/accessibility-check.svg)

3. For image-only content use **Scan & OCR > In this file** before tagging. For a title failure press `⌘D` (Windows `Ctrl+D`), fill **Description > Title** and set **Initial View > Show > Document Title**.

4. Review **Needs Manual Check** for logical sequence and contrast. **Skipped By User** records omitted checks. Use **Check Again** after repairs and **Open accessibility report** to see the findings. Passed automatic rules alone cannot establish accessibility.
