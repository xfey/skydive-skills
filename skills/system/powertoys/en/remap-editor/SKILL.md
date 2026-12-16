---
name: powertoys-remap-editor
title: "Configure tap-only keys in the unified Keyboard Manager editor"
description: "Separate a key’s solo action from its role in combinations and filter saved mappings."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Keyboard Manager", "New remapping", "Alone (tap)"]
sources:
  - title: "Keyboard Manager · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
  - title: "KeyboardManagerProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/KeyboardManagerProperties.cs"
---

# Configure tap-only keys in the unified Keyboard Manager editor

Separate a key’s solo action from its role in combinations and filter saved mappings.

1. In **PowerToys Settings > Keyboard Manager**, enable **Try the new editor**. Select **Open editor** or press **Win+Shift+Q** and choose **New remapping**.

2. Under **Trigger** record a single key such as left **Ctrl**. Choose **Action > Remap to key or shortcut** and set the output to **Esc**.

3. For a single-key trigger, choose **Condition > Alone (tap)** to send Esc only when tapping the source by itself. **Always** also remaps it in combinations.

![Trigger — Left Ctrl → Solo tap — Esc → Combination — Ctrl + C](./assets/diagram.svg)

4. Save and use **Filter remappings** to narrow the list by modifier or application. **Global only** isolates mappings without a target application.

5. Edit the matching row to change its condition or remove the row to restore normal behavior. Avoid overlapping a general Ctrl mapping with a left-only mapping.
