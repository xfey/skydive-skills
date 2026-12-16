---
name: indesign-running-headers
title: "Running headers from paragraph or character styles"
description: "Extract the first or last styled text on a page and handle pages without a new match."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Text Variables", "Running Header", "First On Page", "Last On Page"]
sources:
  - title: "Create running headers and footers"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/create-running-headers-footers.html"
  - title: "Create and manage text variables"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/create-manage-text-variables.html"
  - title: "Text variables overview"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/conditional-and-variable-text/text-variables-overview.html"
---

# Running headers from paragraph or character styles

A running header variable reads styled text and displays its value in a separate frame.

1. **Source.** Open `Type > Text Variables > Define > New`. Choose **Running Header (Paragraph Style)** for an entire heading or **Running Header (Character Style)** for just the marked phrase. Choose its source style.

2. **Selection.** Under Use choose First On Page or Last On Page. If no match occurs, the latest match from earlier pages carries forward. Before the first match the variable is empty.

![First On Page · First matching paragraph · Last On Page · Last match carries to the next page](./assets/running-headers.svg)

3. **Format.** Set Text Before, Text After, Delete End Punctuation and Change Case in the variable definition. These transformations leave the source text intact.

4. **Insert.** In a parent frame choose `Type > Text Variables > Insert Variable` and select the definition. Give this frame its own paragraph style. A variable behaves as one unbreakable unit, so use a shorter character-style source for long headings.
