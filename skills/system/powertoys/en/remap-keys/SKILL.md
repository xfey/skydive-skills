---
name: powertoys-remap-keys
title: "Remap or swap keys in Keyboard Manager"
description: "Replace a physical key, create a two-way swap and account for embedded shortcuts."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Keyboard Manager", "Remap a key", "Swap keys"]
sources:
  - title: "Keyboard Manager · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# Remap or swap keys in Keyboard Manager

Replace a physical key, create a two-way swap and account for embedded shortcuts.

1. In **PowerToys Settings > Keyboard Manager**, use **Open editor > New remapping** or the legacy **Remap a key**. Keep Keyboard Manager enabled and PowerToys running.

2. Record a **Trigger** and choose **Action > Remap to key or shortcut**. The legacy columns are **Select** and **To send**.

3. A row from **Caps Lock** to **Esc** changes only Caps Lock. For a swap add a second row from **Esc** to **Caps Lock** and save both together.

![Source — Caps Lock → Output — Esc → Reverse row — Esc → Caps Lock](./assets/diagram.svg)

4. A remapped key also changes combinations containing it. To limit the change to one combination, remove the key row and use **Remap a shortcut**.

5. Most **Fn** keys never reach the editor. **F1–F24** can be mapped. Windows reserves **Win+L** and **Ctrl+Alt+Delete**.
