---
name: acrobat-tags-tree
title: "Repair the accessibility tags tree"
description: "Find the tag for selected text and adjust heading levels, parentage and content references."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Accessibility tags", "Tag tree", "Heading", "Paste Child"]
sources:
  - title: "Edit document structure with the Content and Tags panels (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/editing-document-structure-content-tags.html"
  - title: "Create and verify PDF accessibility (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html"
---

# Repair the accessibility tags tree

Find the tag for selected text and adjust heading levels, parentage and content references.

1. For an untagged PDF choose `All tools > Prepare for accessibility > Automatically tag PDF`. For an already repaired file work in **View > Show/Hide > Side panels > Accessibility tags**. Regenerating the tree can overwrite manual edits.

2. Select text on the page and choose **Options > Find Tag From Selection**. Enable **Highlight Content** and expand the tag. Its content reference connects logical structure to the visible text.

![Document → Root · H1 → Heading · P → Paragraph content](./assets/tags-tree.svg)

3. Open **Properties** to change the element type to H1, H2 or P. Editing the tag title alone leaves its semantic type unchanged. Use **New Tag** for a missing container and move its children inside.

4. Cut a misplaced tag and select the destination. **Paste** inserts after it at the same level. **Paste Child** nests within it. Expand the moved branch to confirm it retains the correct content references and reading sequence.
