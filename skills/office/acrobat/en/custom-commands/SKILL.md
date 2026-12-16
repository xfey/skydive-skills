---
name: acrobat-custom-commands
title: "Custom commands and reusable tool settings"
description: "Package one configured command for the active PDF and manage variants independently."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Custom Commands", "Use guided actions", "Command options"]
sources:
  - title: "Use guided actions (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/action-wizard-acrobat-pro.html"
  - title: "Add watermarks to PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/add-backgrounds-and-watermarks/add-watermarks.html"
---

# Custom commands and reusable tool settings

Package one configured command for the active PDF and manage variants independently.

1. Choose `All tools > Use guided actions > Custom Commands > New Custom Command`. Pick one supported command such as a watermark or header and footer in the left pane. It runs on the active document.

2. Give the command a label and tooltip that identify the output. Choose **Command options** to set parameters, for example rotation and opacity for a text watermark, and confirm the tool dialog.

![Command → Watermark · Options → 45° · 25% · Scope → Active PDF](./assets/custom-commands.svg)

3. Choose whether to show the command-specific options at run time. Show them for variable page ranges or hide them for fixed values. Confirm with **OK** and select the new name under **Custom Commands** to run it.

4. Use **Add and manage > Custom commands > Manage custom commands** to copy a variant, reorder, import or export. For multiple steps or a folder of PDFs use **Actions > New action**.
