---
name: macos-shortcuts-url-requests
title: "Get Contents of URL methods, headers and request bodies"
description: "Configure GET queries or send typed JSON, form fields and binary files."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Get Contents of URL", "Headers", "Request Body", "JSON"]
sources:
  - title: "Request your first API · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/request-your-first-api-apd58d46713f/7.0/mac/26"
  - title: "Parsing JSON · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/parsing-json-apdde2dfe749/7.0/mac/26"
  - title: "Get Dictionary Value action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/get-dictionary-value-action-apdf01294032/7.0/mac/26"
---

# Get Contents of URL methods, headers and request bodies

Configure GET queries or send typed JSON, form fields and binary files.

1. Add **URL** and enter the endpoint. For GET, append query pairs after `?` and separate them with `&`. URL-encode dynamic values individually.

2. Add **Get Contents of URL**, expand **Show More** and choose **Method**. In **Headers** add a name and value, such as `Accept` and `application/json`.

3. POST, PUT and PATCH reveal **Request Body**. Choose **JSON** and set each field’s type explicitly so a number stays numeric.

![URL — ?page=2 → Get Contents of URL — GET + Headers → Get Dictionary Value — items](./assets/diagram.svg)

4. Use **Form** for named fields and file parts, or **File** for a raw body containing just the selected file. Match the endpoint’s expected encoding.

5. Inspect the response with **Quick Look**. Read a JSON object with **Get Dictionary Value** or iterate an array with **Repeat with Each**.
