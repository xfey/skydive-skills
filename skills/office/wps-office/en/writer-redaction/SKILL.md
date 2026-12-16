---
name: wps-office-writer-redaction
title: "Document Redaction and reversible masking"
description: "Select sensitive data categories and review individual replacements before saving a copy."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "AI Document Redaction", "Partial", "Full"]
sources:
  - title: "User Guide for Document Redaction"
    url: "https://help.wps.com/c/wps-member-services-features/2100068838160789505-user-guide-for-document-redaction"
  - title: "WPS Docs Output to PDF Feature Guide"
    url: "https://help.wps.com/c/wps-docs-quick-start/2104741989903355905-wps-docs-output-to-pdf-feature-guide"
---

# Document Redaction and reversible masking

On the supported Writer ribbon open `Premium > Export as PDF > AI Document Redaction`. WPS lists this tool for eligible paid plans. Availability varies by region and build.

1. The tool reads and parses the document. Choose categories such as names, addresses, phone numbers and email addresses. Select all only when every category should be scanned.

2. In the results pane compare **Original** and **Redacted** alongside the reason. Use partial or full masking where offered. Review repeated names and ambiguous matches separately.

![Detected · Partial · Full](./assets/writer-redaction.svg)

3. Choose **Ignore** for a false positive or **Replace** for one confirmed match. **One-click Redact** applies the remaining batch. Save the generated copy separately.

4. WPS describes this operation as reversible and retains the original. Treat the masked document as a separate working copy. It offers no guarantee of irreversible removal from a PDF.
