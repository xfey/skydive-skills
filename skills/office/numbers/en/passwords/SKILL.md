---
name: numbers-passwords
title: "Spreadsheet passwords, Touch ID and exports"
description: "Control who can open a spreadsheet and choose whether exported copies inherit its password."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Set Password", "Touch ID", "Change Password"]
sources:
  - title: "Password-protect a Numbers spreadsheet on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan42502bf11/mac"
  - title: "Export to other file formats in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/export-to-excel-or-another-file-format-tan3b922d4ad/15.4/mac/1.0"
---

# Spreadsheet passwords, Touch ID and exports

Control who can open a spreadsheet and choose whether exported copies inherit its password.

1. Choose `File > Set Password`, enter and verify the password and click **Set Password**. A spreadsheet has one opening password. Numbers cannot recover a forgotten one.

2. Where offered, enable **Remember this password in my keychain** for local access. On a Mac with fingerprints configured, enable **Use Touch ID** in Numbers settings.

3. Choose `File > Change Password` to replace it. For removal, enter the old password in that dialog and click **Remove Password**.

![Original → 1 password → Open · Mac → Touch ID → Local unlock · PDF · Excel → Inherit → Change · remove](./assets/diagram.svg)

4. Changing the password on a shared file replaces the existing one for participants. Sharing access and the password are separate, so invited editors still need the current password.

5. PDF and Excel exports inherit protection. In the export dialog keep **Require password to open**, choose **Change Password** for a different one or deselect the checkbox to export an unprotected copy.
