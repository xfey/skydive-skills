---
name: indesign-character-styles
title: "Character styles and local formatting"
description: "Define reusable character attributes that adapt to the surrounding paragraph."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Character Styles", "Style Overrides", "Break Link to Style"]
sources:
  - title: "Create and edit text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/create-and-edit-text-styles.html"
  - title: "Override text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/override-text-styles.html"
  - title: "Break the link between text and its style"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/break-links-to-text-styles.html"
---

# Character styles and local formatting

A character style covers a text range. Leaving an attribute unspecified lets the underlying paragraph control it.

1. **Define.** Deselect text and open `Window > Styles > Character Styles > New Character Style`. Use [None] as the base and set only the required font style or color.

2. **Check scope.** Inspect Style Settings in General. An explicit 12 pt size forces 12 pt in a 20 pt heading too. Clear the size field to let both paragraphs supply it.

![Color only · Size follows the paragraph · Color + size · Fixed 12 pt in both paragraphs](./assets/character-styles.svg)

3. **Apply.** Select the range and click the style. A second manually applied character style replaces the first. For a combined variant base the new style on the first and add the extra attribute.

4. **Remove or freeze.** Select [None] to remove the named character style. **Break Link to Style** retains its appearance as local formatting. Editing the original definition then leaves that range unchanged.
