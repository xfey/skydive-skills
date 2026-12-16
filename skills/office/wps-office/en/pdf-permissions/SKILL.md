---
name: wps-office-pdf-permissions
title: "Open passwords, editing permissions and certificates"
description: "Separate access to a PDF from allowed operations after opening."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Document Encryption", "Open", "Permissions", "Certificate"]
sources:
  - title: "Guide to Using Document Encryption in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2082274403880873985-guide-to-using-document-encryption-in-wps-pdf-for-mac"
  - title: "Guide to Using Certificate Encryption Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534318228459522-guide-to-using-certificate-encryption-feature-in-wps-pdf"
  - title: "WPS PDF文档加密功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534311748259842"
---

# Open passwords, editing permissions and certificates

Open `Protect > Document Encryption` in WPS PDF on Mac or Windows. The encryption dialog offers an open password and an editing and extraction password.

1. **Set Open Password** requires a password to read the file. WPS specifies 6–128 case-sensitive characters for this field.

2. Enable **Set Edit and Page Extraction Password** to control operations after opening. Review print, copy, comment, page insertion and deletion, and form permissions individually.

![Open · Permissions · Certificate](./assets/pdf-permissions.svg)

3. Confirm and save. Reopen with the authorized password to change or clear protection through the same dialog. A permissions password alone can still allow viewing.

4. Windows **Protect > Certificate Encryption** can restrict access to selected certificate holders. It is separate from signing a document to attest its integrity.
