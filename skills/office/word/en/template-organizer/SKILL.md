---
name: word-template-organizer
title: "Word templates, Normal.dotm and the style Organizer"
description: "Separate document creation from template editing and copy named styles between files without replacing all defaults."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["DOTX", "Normal.dotm", "Organizer", "Templates and Add-ins"]
sources:
  - title: "Save a Word document as a template | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/save-a-word-document-as-a-template"
  - title: "Understanding Styles in Microsoft Word - A Tutorial in the Intermediate Users Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/styles.htm"
---

# Word templates, Normal.dotm and the style Organizer

A `.dotx` is a macro-free starting document. A `.dotm` can store macros. **Normal.dotm** supplies the user’s default blank document settings.

1. Use `File > Save as Template` (Windows `File > Save As > Word Template`). Create a document from **New from Template** or **New > Personal**. Use **File > Open** on the template itself to revise its source.

2. Open `Tools > Templates and Add-ins > Organizer` on Mac. On Windows use `Home > Styles` launcher, then `Manage Styles > Import/Export`.

![Template actions and destination](./assets/template-organizer.svg)

3. On **Styles** use **Close File** then **Open File** on either side to replace the default Normal.dotm target. Select the source styles, inspect the direction of **Copy** and include any custom base styles.

4. Copying a same-name definition can reformat existing paragraphs. **Automatically update document styles** in Templates and Add-ins reimports template styles on opening. Leave it off for a one-time transfer.
