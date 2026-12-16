---
name: word-restrict-editing
title: "Restrict Editing, exceptions and form protection"
description: "Restrict changes to selected ranges or form fields and distinguish Windows exceptions from Mac protection modes."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Restrict Editing", "Exceptions", "Read only", "Protect Form"]
sources:
  - title: "Allow changes to parts of a protected Word document | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/allow-changes-to-parts-of-a-protected-word-document"
  - title: "Create a form in Word that users can complete or print | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/create-a-form-in-word-that-users-can-complete-or-print"
---

# Restrict Editing, exceptions and form protection

Windows **Restrict Editing** combines a document-wide editing rule with optional editable regions. Mac offers document protection and form controls through separate commands.

1. On Mac open `Review > Protect > Protect Document`. Choose protection for tracked changes, comments, read-only access or forms as available. For legacy fields use `Developer > Protect Form`.

2. Windows `Review > Restrict Editing` offers **Formatting restrictions** for permitted styles and **Editing restrictions** for the type of change. Choose **No changes (Read only)** for editable exceptions.

![Read-only document with an editable region](./assets/restrict-editing.svg)

3. Select an editable range and check **Everyone** or a named group in **Exceptions**. Repeat for disjoint ranges. Use Windows for this exception list. **Filling in forms** instead limits input to form fields.

4. Choose **Yes, Start Enforcing Protection** and optionally set a password. **Stop Protection** reopens the settings and requests that password if set.
