---
name: libreoffice-writer-fields
title: "Fixed and live document fields"
description: "Insert date and document properties and distinguish field names from values."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Fields", "Date", "Document Information"]
sources:
  - title: "About Fields"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/fields.html"
  - title: "Inserting a Fixed or Variable Date Field"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/fields_date.html"
  - title: "Fields"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/04090000.html"
---

# Fixed and live document fields

Press `⌘F2` (`Ctrl+F2`) or choose `Insert > Field > More Fields` for field types, formats and options.

1. On the document tab choose a date. A fixed date keeps its insertion value. The variable form follows the current date when refreshed.

2. Document information fields read properties such as title or author. Edit the source metadata in `File > Properties`.

![Fixed · Variable · Plain text](./assets/writer-fields.svg)

3. Toggle `View > Field Names` to expose identifiers. Field shading helps locate results without adding a printed background.

4. Press `F9` to refresh fields. Converting a field to text keeps its displayed value but ends future updates.
