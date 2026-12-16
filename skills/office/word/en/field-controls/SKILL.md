---
name: word-field-controls
title: "Field codes, updates, locking and unlinking"
description: "Create real field braces, inspect code and result views, and choose between pausing updates and converting to text."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Field codes", "Update Field", "Lock field", "Unlink field"]
sources:
  - title: "Insert, edit, and view fields in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-edit-and-view-fields-in-word"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
  - title: "Update fields | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/update-fields"
---

# Field codes, updates, locking and unlinking

A **field** stores instructions and a displayed result. Viewing the instructions and recalculating the result are separate actions.

1. Use `Insert > Field` (Windows `Insert > Quick Parts > Field`) or press `⌘F9` (`Ctrl+F9`). Type `DATE \@ "yyyy-MM-dd"` inside the generated braces. Ordinary typed braces stay literal. Windows offers more field-specific editing dialogs than Mac.

2. `Shift+F9` toggles one selected field. `⌥F9` (`Alt+F9`) switches all codes. Press `F9` to update the selection, adding Fn on a Mac if the keys operate hardware controls.

![What survives a field operation](./assets/field-controls.svg)

3. Select the body with `⌘A` (`Ctrl+A`) and press `F9`. Update headers, footers and text boxes separately. Refresh dependent references again after pagination changes.

4. Lock the selected field with `⌘F11` (`Ctrl+F11`), unlock with `⌘⇧F11` (`Ctrl+Shift+F11`). `⌘⇧F9` (`Ctrl+Shift+F9`) unlinks a supported field and retains only its current result.
