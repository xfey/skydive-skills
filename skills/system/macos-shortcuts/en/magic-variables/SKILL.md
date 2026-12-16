---
name: macos-shortcuts-magic-variables
title: "Magic Variables and their source actions"
description: "Bind a field to an earlier result, trace the token and clear a binding."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Magic Variable", "Insert Variable", "Select Variable", "Reveal"]
sources:
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# Magic Variables and their source actions

Bind a field to an earlier result, trace the token and clear a binding.

1. Control-click where the value belongs in a text field. Choose `Insert Variable > Select Variable` to reveal blue output tokens below actions.

2. Click the token below the producing action. It can skip intervening actions and can be reused in multiple later fields.

3. For a pop-up or checkbox, Control-click the control itself and choose **Select Variable**. A dynamic toggle takes 1 for on and 0 for off.

![Insert Variable — Select Variable → Blue token — Earlier result → Reveal — Source action](./assets/diagram.svg)

4. Click a token and edit **Variable Name** to rename all references. **Reveal** scrolls to the source action and highlights it.

5. Delete an inline token with the insertion point just after it. For a parameter, Control-click its token and choose **Clear**.
