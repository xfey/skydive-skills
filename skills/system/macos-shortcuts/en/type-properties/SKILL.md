---
name: macos-shortcuts-type-properties
title: "Type conversion and property extraction"
description: "Use the variable editor to extract different properties from one content object."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Type", "Content Graph", "File", "Image", "Date"]
sources:
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
  - title: "The Content Graph engine · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/the-content-graph-engine-apd4618db957/7.0/mac/26"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
---

# Type conversion and property extraction

Use the variable editor to extract different properties from one content object.

1. Click a variable token and open **Type**. The Content Graph attempts the selected conversion for this use of the value.

2. Choose **File** and select **Name** or **File Extension** below the type. Selecting a property makes that detail the token’s output.

3. Use the same source as **Image** to read **Width**, **Height** or **Date Taken**. Missing camera metadata can leave a property empty.

![File — Name • Extension · Image — Width • Height · Date — Custom format](./assets/diagram.svg)

4. For a recognizable timestamp choose **Date** and adjust its format. Keep a date-valued reference for calculations before converting it to **Text**.

5. For JSON objects choose **Dictionary** and pass the object to **Get Dictionary Value**. Inserting it into surrounding prose coerces it to text.
