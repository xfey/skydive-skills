---
name: word-style-types
title: "Paragraph, character and linked styles"
description: "Choose a style type by selection scope and control which changes propagate to dependent styles."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Styles", "Linked styles", "Heading 1", "Based on"]
sources:
  - title: "Customize or create new styles in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/customize-or-create-new-styles"
  - title: "Understanding Styles in Microsoft Word - A Tutorial in the Intermediate Users Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/styles.htm"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
---

# Paragraph, character and linked styles

**Paragraph** styles carry spacing, outline level and font settings. **Character** styles change text within a paragraph.

1. Open `Home > Styles Pane > New Style` (Windows `Home > Styles` dialog launcher, then **New Style**). Choose **Style type** before saving.

2. For **Linked (paragraph and character)**, select just a phrase to style those characters. Click anywhere with no selection to style the paragraph. Windows **Disable Linked Styles** suppresses phrase use.

![Selection boundaries determine style scope](./assets/style-types.svg)

3. Set **Style based on** for inheritance. A changed base font passes through until the child explicitly specifies its own font. **Style for following paragraph** chooses the style after Return.

4. Apply Heading 1 with `⌘⌥1` (`Ctrl+Alt+1`), substituting 2 or 3 for lower levels. Use **Modify > Format > Paragraph** on the style to revise all instances.
