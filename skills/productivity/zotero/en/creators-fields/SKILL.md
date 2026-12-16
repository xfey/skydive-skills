---
name: zotero-creators-fields
title: "Creator roles, institutional names and title case"
description: "Correct name parsing, preserve institutional authors and supply titles that CSL can format."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Info", "Author", "Editor", "Sentence case"]
sources:
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero · Zotero Item Types and Fields"
    url: "https://www.zotero.org/support/kb/item_types_and_fields"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Creator roles, institutional names and title case

Select a record and open **Info**. Set **Item Type** before editing creators. A chapter needs its own title, book title and chapter authors. Changing type can discard fields.

1. Click the role at the left of a name to change author to editor or translator. Use **+** or `⇧Return` (`Shift+Enter`) for another creator. Order affects citation output.

2. Use **Switch to Two Fields** for family and given names. **Swap First/Last** corrects reversed imports without retyping. Keep initials with the given name.

![Family + given → Personal name · One text field → Organization · Author / Editor → CSL role](./assets/creators-fields.svg)

3. Choose **Switch to Single Field** for an organization. The whole string survives styles that invert personal names or abbreviate given names.

4. For English titles, right-click the title field to convert to sentence case, then restore capitals in proper nouns and acronyms. CSL styles can supply title case on output.
