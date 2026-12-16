---
name: pixelmator-pro-applescript-batch
title: "AppleScript batch edits in Script Editor"
description: "Use the app dictionary and a document loop to apply one style change to open documents."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["AppleScript", "Script Editor", "styles"]
sources:
  - title: "Automate tasks in Pixelmator Pro"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/pixelmator-pro-basics/automate-tasks-in-pixelmator-pro"
  - title: "Advanced automation and scripting with AppleScript"
    url: "https://support.pixelmator.com/faq-pixelmator-pro/advanced-workflows/advanced-automation-and-scripting-with-applescript"
---

# AppleScript batch edits in Script Editor

1. In Script Editor choose `File > Open Dictionary` (⇧⌘O), then **Pixelmator Pro**. Inspect document, layer and styles. Effects are layer elements while styles and color adjustments are properties.

2. Open only the working copies to include in this batch. The script iterates over every open document and changes the first layer’s stroke width. Use layers with an enabled stroke.

3. Choose `File > New` (⌘N) and enter the following AppleScript.

```applescript
tell application "Pixelmator Pro"
    repeat with docRef in documents
        tell the styles of the first layer of docRef to set the stroke width to 5.0
    end repeat
end tell
```

4. Compile with `⌘K` and run with `⌘R`. A document reference inside the loop keeps each edit tied to that document even if window focus changes.

5. This edits open documents in place without exporting or closing them. Inspect **Style > Stroke** and save the working copies. Save the script separately as `.scpt` for reuse.

![Open documents / First layer each / Stroke width · 5](./assets/diagram.svg)
