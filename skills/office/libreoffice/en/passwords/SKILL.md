---
name: libreoffice-passwords
title: "Open passwords, read-only mode and PDF permissions"
description: "Distinguish encrypted documents from editing preferences and PDF restrictions."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Encryption", "Read-only", "PDF Permissions"]
sources:
  - title: "Protecting Content in LibreOffice"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/protection.html"
  - title: "Security"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/01100600.html"
  - title: "PDF Export Security"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_security.html"
---

# Open passwords, read-only mode and PDF permissions

Choose `File > Save As` with an OpenDocument format and enable **Save with password**.

1. Enter and confirm the opening password to encrypt document contents. Reopening the saved file requires this password.

2. To save an unencrypted copy, open the document with its password and clear the password option during Save As.

![ODF password · Read-only · PDF permissions](./assets/passwords.svg)

3. `File > Properties > Security > Open file read-only` discourages accidental changes. Readers can still view the content and save a copy.

4. For ordinary PDF export use `Security > Set Passwords`. Opening and permission passwords are separate. Print and edit restrictions depend on reader support.
