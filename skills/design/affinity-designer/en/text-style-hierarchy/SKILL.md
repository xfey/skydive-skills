---
name: affinity-designer-text-style-hierarchy
title: "Paragraph, character and group styles"
description: "Build inherited typography and apply a sequence of styles to successive paragraphs."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Group", "Paragraph", "Character", "Text Styles", "Next style"]
sources:
  - title: "Affinity Designer 2 · Text Styles panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/textStylesPanel.html"
  - title: "Affinity Designer 2 · Creating and managing text styles"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Text/textStyles_create.html"
  - title: "Affinity Designer 2 · Text style types"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Text/textStyles_types.html"
---

# Paragraph, character and group styles

Build inherited typography and apply a sequence of styles to successive paragraphs.

1. Open **Window > Text > Text Styles**. Place the caret in a formatted paragraph and click **Create Paragraph Style**. Use **Create Character Style** for a selected run that needs its own formatting.

2. Choose **Create Group Style** for shared definitions. A group is an inheritance parent and cannot be applied directly. Set a child’s **Based on** to the group and override only the differing attributes.

![Paragraph, character and group styles · Group · Paragraph · Character](./assets/controls.svg)

3. Turn on **Show Hierarchical** in the panel menu to inspect dependencies. Edit the parent to propagate inherited changes. Use **Update Paragraph Style** to redefine a style from current formatting.

4. In **Edit Text Style** set **Next style** for the paragraph created by **Return** (**Enter**). For existing paragraphs select them and choose **Apply … Then Next Styles** from the first style’s menu.
