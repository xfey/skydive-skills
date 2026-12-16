---
name: powertoys-remap-chords
title: "Record two-stage Keyboard Manager chords"
description: "Share a modifier prefix and branch by a second action key."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Keyboard Manager", "Chords", "Allow chords"]
sources:
  - title: "Keyboard Manager · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# Record two-stage Keyboard Manager chords

Share a modifier prefix and branch by a second action key.

1. Press **Win+Shift+Q** and select **New remapping > Trigger**. In the legacy **Keyboard Manager > Remap a shortcut** dialog, add a row and select **Edit**.

2. Enable **Allow chords** in the recorder. A chord accepts one or more modifiers and two successive non-modifier keys, up to five keys total in the legacy editor.

3. Record **Ctrl+Shift+V**, then **U**. Confirm both stages appear in the source and select **Volume Up** as the output.

![Prefix — Ctrl + Shift + V → Second key — U or D → Action — Volume up / down](./assets/diagram.svg)

4. Add a second row sharing **Ctrl+Shift+V** and ending in **D**. Send **Volume Down**. The comma in a displayed chord separates stages.

5. If the prefix already pastes in an editor, choose another prefix or restrict both rows with **Target app**. Save both mappings.
