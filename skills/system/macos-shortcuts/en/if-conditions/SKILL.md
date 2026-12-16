---
name: macos-shortcuts-if-conditions
title: "If, Otherwise and multiple conditions"
description: "Combine typed comparisons with Any or All and retrieve the executed branch’s output."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["If", "Otherwise", "Any", "All", "If Result"]
sources:
  - title: "Use If actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-if-actions-apd83dcd1b51/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# If, Otherwise and multiple conditions

Combine typed comparisons with Any or All and retrieve the executed branch’s output.

1. Add **If**, click its input and select a variable. Click the token’s **Type** if the condition menu offers text comparisons for a number.

2. Click **Condition**. Text offers **contains** and **is**, while numbers expose **is greater than** and **is between**.

3. Click **+**, then **Condition**, and fill the next comparison. **Any** needs one match and **All** needs every comparison to match.

![Conditions — 8 > 5   •   8 < 7 · Any — If → true · All — Otherwise → false](./assets/diagram.svg)

4. Place the true path above **Otherwise** and the false path below it. Nest another **If** to group comparisons with different logic.

5. Below **End If**, select **If Result**. The last output in the path taken supplies this value, so end both paths with compatible types.
