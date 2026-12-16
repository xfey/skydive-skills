---
name: pages-passwords
title: "Document passwords, Touch ID and export copies"
description: "Distinguish encryption from editing locks and control which copies inherit a password."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Set Password", "Touch ID", "Locked", "Encryption"]
sources:
  - title: "Password-protect a Pages document on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/password-protect-a-document-tanca246d3ac/15.4/mac/1.0"
  - title: "Lock a Pages document on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/lock-a-document-tan9efdf9906/mac"
  - title: "Convert to Word, PDF, or another file format in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/export-to-word-pdf-or-another-file-format-tance1161f26/14.4/mac/1.0"
---

# Document passwords, Touch ID and export copies

Distinguish encryption from editing locks and control which copies inherit a password.

1. Choose `File > Set Password`, enter and verify the password, then click **Set Password**. Pages encrypts the file. A hint can help recall the password but cannot reset it.

2. On a configured Mac, select **Open with Touch ID** to use a fingerprint. Otherwise **Remember this password in my keychain** may appear. Other devices still need access to the password.

3. Choose `File > Change Password` to enter the old and new passwords. To remove encryption enter the old password and click **Remove Password**. Earlier saved versions retain their previous protection.

![Locked — Editing guard · Set Password — Encrypted document · Export — Separate password](./assets/diagram.svg)

4. For an editing guard, click the document name at the top of the window and select **Locked**. This can prevent accidental edits but does not restrict who can read the document.

5. PDF and Word copies normally inherit the password. Under **Require password to open**, retain it, choose **Change Password** for the copy, or clear the checkbox to export an unprotected file.
