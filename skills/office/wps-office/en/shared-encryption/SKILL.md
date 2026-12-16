---
name: wps-office-shared-encryption
title: "Document encryption and edit passwords"
description: "Separate file-open protection from edit permission and apply password changes to a local file."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Office", "Document Encryption", "Open password", "Edit password", "Read-only"]
sources:
  - title: "Guide to Document Encryption Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-quick-start/2079220550923386881-guide-to-document-encryption-feature-in-wps-slides-for-mac"
  - title: "WPS Slides Document Encryption Feature User Guide"
    url: "https://help.wps.com/c/wps-slides-quick-start/2104502264273686530-wps-slides-document-encryption-feature-user-guide"
  - title: "WPS Sheets Document Encryption Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459957688193026-wps-sheets-document-encryption-feature-user-guide"
  - title: "More features in Encryption"
    url: "https://www.wps.com/academy/more-features-in-encryption/1862217/"
  - title: "WPS文字文档加密功能使用指南"
    url: "https://help.wps.cn/c/docs-syypz/2118229163440123906"
---

# Document encryption and edit passwords

In Spreadsheets use `File > Document Encryption > Password Encryption`. In Presentation use `File > Encrypt Document` on Mac (`File > Document Encryption` on Windows). Older Writer interfaces use `Menu > Options > Security`.

1. In Spreadsheets enable **Open Permission Password** to require a password before displaying content. Enter at least four characters and confirm. Case matters.

2. An **Edit Permission Password** alone allows reading. Without it, edits must be saved as a separate copy. When both passwords are set, passing the open prompt grants only viewing access.

![Open password · Edit password · Read-only](./assets/shared-encryption.svg)

3. Confirm the dialog and save with `⌘S` (`Ctrl+S`). To encrypt a separate workbook instead, open `File > Save As > Encryption` and give the copy a different name.

4. To remove a password, open the file with the required credentials, clear that specific box and save again. Worksheet protection and cloud sharing roles have separate controls.
