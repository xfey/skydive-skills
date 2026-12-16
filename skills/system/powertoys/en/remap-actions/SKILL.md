---
name: powertoys-remap-actions
title: "Send text, open a URI or start an app from a shortcut"
description: "Insert Unicode text, open a registered link or pass launch arguments to a program."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Keyboard Manager", "Text", "Open URI", "Start App"]
sources:
  - title: "Keyboard Manager · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
---

# Send text, open a URI or start an app from a shortcut

Insert Unicode text, open a registered link or pass launch arguments to a program.

1. Press **Win+Shift+Q**, choose **New remapping**, record a shortcut and open **Action**. URL and app actions require a combination. The legacy entry is **Keyboard Manager > Remap a shortcut**.

2. Select **Insert text** (legacy **Text**) and enter a Unicode string. The mapping types it into the focused field. A literal URL here is inserted as text.

3. Choose **Open URL** (legacy **Open URI**) and supply the complete path or URI, such as `ms-settings:display`, to open it through its registered handler.

![Text — Insert characters → Open URI — ms-settings:display → Start App — Path + arguments](./assets/diagram.svg)

4. For **Open app** (legacy **Start App**), fill **Program path**, **Arguments** and **Start in directory** separately. The executable path expands environment variables.

5. Set **If already running** to show the existing window, start another instance or do nothing. **Run as** selects the launch user or privilege level. App targeting restricts where the shortcut works.
