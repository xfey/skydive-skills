---
name: libreoffice-writer-text-styles
title: "Paragraph and character styles"
description: "Separate paragraph structure from inline emphasis and update shared definitions."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Paragraph Styles", "Character Styles", "Next Style"]
sources:
  - title: "Styles in Writer"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/05130000.html"
  - title: "Creating New Styles From Selections"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/stylist_fromselect.html"
  - title: "Updating Styles From Selections"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/stylist_update.html"
---

# Paragraph and character styles

In Writer open `View > Styles` with `⌘T` (`F11`). The icons above the list select the style family.

1. With the caret in a paragraph, double-click a **Paragraph Style**. Spacing, indents and outline level apply to the full paragraph.

2. Select a run before applying a **Character Style**. Only its defined attributes override the underlying paragraph font.

![Paragraph · Character · Next style](./assets/writer-text-styles.svg)

3. Use **New Style from Selection** to capture formatting. Set the parent for inheritance and the next style for the paragraph created by Return.

4. Right-click a style to edit all its uses. **Update Selected Style** instead takes the current formatting back into the definition.
