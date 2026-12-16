---
name: acrobat-password-security
title: "Open passwords, permissions and AES compatibility"
description: "Control who can read a PDF and which changes, copying and printing readers can perform."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Encrypt with Password", "Permissions", "AES-256"]
sources:
  - title: "Encrypt PDFs with passwords"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/protect-with-passwords/encrypt-pdfs-with-password.html"
  - title: "Restrict printing, editing, and copying PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/protect-with-passwords/restrict-printing-editing-and-copying-pdfs.html"
  - title: "Protect PDFs with password security policies"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/security-policies/create-password-policy.html"
---

# Open passwords, permissions and AES compatibility

Control who can read a PDF and which changes, copying and printing readers can perform.

1. Select `All tools > Protect a PDF > Advanced options > Encrypt with Password`. Confirm the security change. Enable **Require a password to open the document** and set **Document Open Password** to restrict reading.

2. Under **Permissions**, enable **Restrict editing and printing of the document**. Set a different **Change Permissions Password**. Permissions alone allow opening without a password and rely on the viewer enforcing them.

![Open password → Read access · Permissions → Print / Edit / Copy · Acrobat X+ → AES-256](./assets/password-security.svg)

3. Set **Printing Allowed** to none, low or high resolution. **Changes Allowed** can permit form filling and signing while blocking page edits. Set copying and screen-reader access independently where available.

4. In **Compatibility**, Acrobat X and later uses 256-bit AES, Acrobat 7 and later uses 128-bit AES. If metadata is excluded it can remain readable. Confirm passwords and save to activate encryption.
