---
name: indesign-conditional-text
title: "Conditional text and visibility sets"
description: "Maintain content variants in one story and save combinations of visible conditions."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Conditional Text", "Condition Sets", "Indicators"]
sources:
  - title: "Conditional text overview"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/conditional-text-overview.html"
  - title: "Create and edit conditional text"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-edit-conditional-text.html"
  - title: "Use condition sets"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/use-condition-sets.html"
---

# Conditional text and visibility sets

Conditional text reflows when hidden. Unconditional text remains in every version.

1. **Define.** Open `Window > Type & Tables > Conditional Text` and choose **New Condition**. Set a name, indicator style and color. Indicators can be displayed for editing without printing them.

2. **Assign.** Select text, including any spaces or paragraph returns specific to the variant. Click a condition to apply it. `⌥`‑click (`Alt`‑click) a condition to replace other assignments. [Unconditional] removes them.

![A visible · B hidden · A + B remains visible · Both hidden · Unconditional text closes the gap](./assets/conditional-text.svg)

3. **Visibility.** Toggle the eye. Text tagged A and B stays visible if either condition is visible. Hide both to exclude that text from search, printing and export.

4. **Sets.** Choose **Show Options > Set > Create New Set** for each visibility combination. Use **Redefine** to store changes. Switching sets can alter page counts and generated references.
