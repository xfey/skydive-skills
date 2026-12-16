---
name: macos-shortcuts-import-questions
title: "Setup and import questions for shared shortcuts"
description: "Replace personal parameters with recipient-supplied values during setup."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Setup", "Question Text", "Default Answer"]
sources:
  - title: "Add import questions to shared shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/add-import-questions-to-shared-shortcuts-apdf330fd3a0/7.0/mac/26"
  - title: "Share shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/share-shortcuts-apdf01f8c054/7.0/mac/26"
  - title: "Use the Ask Each Time variable · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-ask-each-time-variable-apd8b28e2166/7.0/mac/26"
---

# Setup and import questions for shared shortcuts

Replace personal parameters with recipient-supplied values during setup.

1. Double-click the shortcut, click the info button and open **Setup**. Under **Import Questions** click **+** and choose an available action parameter.

2. Fill **Question Text** with the information the recipient should supply. The connected field is cleared when the shortcut is shared.

3. Optionally provide a **Default Answer** suitable for sharing and click **Done**. The recipient’s answer populates the bound field.

![Setup — Add question → Question Text — Choose a folder → Default Answer — Optional](./assets/diagram.svg)

4. Drag questions to set their order. To unbind one select it under **Import Questions** and click **−**.

5. Setup personalizes the imported copy. For a value that should change on every run, Control-click the parameter and select **Ask Each Time**.
