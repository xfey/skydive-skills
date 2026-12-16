---
name: libreoffice-writer-mail-merge
title: "Mail Merge Wizard and address mapping"
description: "Map data columns to address fields and generate per-record documents."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Mail Merge Wizard", "Match Fields", "Address List"]
sources:
  - title: "Mail Merge Wizard"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/mailmerge00.html"
  - title: "Mail Merge Wizard - Addresses"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/mailmerge03.html"
  - title: "Creating a Form Letter"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/form_letters_main.html"
---

# Mail Merge Wizard and address mapping

Start `Tools > Mail Merge Wizard` in Writer. Choose the current document, another document or a template.

1. Choose letter or email output. Select an address list, add a spreadsheet if needed and choose the sheet containing one row per recipient.

2. Choose an address block and open **Match Fields**. Map its components to column headings and step through the preview for empty fields.

![Address list · Match Fields · Output](./assets/writer-mail-merge.svg)

3. Configure the salutation and adjust block placement. Finish the wizard to make the merge controls available.

4. On the mail merge toolbar, **Edit Individual Documents** creates merged content for editing. **Save Merged Documents** offers combined or individual files and a record range.
