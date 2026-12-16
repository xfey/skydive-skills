---
name: macos-preview-pdf-permissions
title: "Open passwords and owner permissions"
description: "Control who can read a PDF and which actions require the owner password."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Require Password To Open Document", "Owner Password", "Edit Permissions"]
sources:
  - title: "Password-protect a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/password-protect-a-pdf-prvw587dd90f/mac"
  - title: "View information about PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac"
  - title: "If you can’t select or copy text in a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/if-you-cant-select-or-copy-text-in-a-pdf-prvw1499/mac"
---

# Open passwords and owner permissions

Control who can read a PDF and which actions require the owner password.

1. `File > Export` → **PDF** → **Permissions** creates a protected copy when you give it a new name. Use `File > Edit Permissions` to revise protection on an existing PDF.

2. Select **Require Password To Open Document** and enter the password twice. Leaving it off allows readers to open the PDF without that prompt.

3. A checked action is allowed without the owner password. Clear a box to require that password. Review printing and copying separately.

![Open · Password  /  Checked · Allowed  /  Cleared · Owner only](./assets/diagram.svg)

4. Distinguish adding annotations or filling forms from inserting, deleting or rotating pages and changing existing content. Grant each available action independently.

5. Enter **Owner Password** twice. Use a distinct value if readers should only open the PDF. Click **Apply**, then **Save** when exporting.

6. Reopen for the changes to take effect. `⌘I` → **Encryption Inspector** shows permissions. Restrictions depend on reader support and cannot conceal visible text.
