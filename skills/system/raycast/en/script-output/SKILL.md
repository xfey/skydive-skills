---
name: raycast-script-output
title: "Select a script output mode and refresh interval"
description: "Show script output in the command list, a notification, a floating message or a full results view."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["@raycast.mode", "fullOutput", "inline", "refreshTime"]
sources:
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
  - title: "Output Modes · Raycast"
    url: "https://github.com/raycast/script-commands/blob/master/documentation/OUTPUTMODES.md"
  - title: "Script Commands · Raycast"
    url: "https://github.com/raycast/script-commands"
---

# Select a script output mode and refresh interval

Show script output in the command list, a notification, a floating message or a full results view.

1. Open a script from a folder registered in **Settings → Script Commands**. In a Bash header, set one `# @raycast.mode` line and save.

2. `# @raycast.mode compact` shows the last output line in a toast. Print a short summary last.

3. `# @raycast.mode fullOutput` opens a separate view for the complete output. Use it for tables, multiline reports or streaming logs.

![compact → Last line in a toast · fullOutput → Complete output view · inline + 1m → First line every minute · silent → Close, then show last line](./assets/diagram.svg)

4. `# @raycast.mode silent` closes Raycast. A final output line can still appear in a floating HUD. Emit no text for a quiet success.

5. `# @raycast.mode inline` shows the first line on the command row. Add `# @raycast.refreshTime 1m` on another line. Omit the interval and Raycast falls back to `compact`.

6. The minimum interval is `10s`. Only the first ten inline commands refresh automatically. Select a row and press `↩` to refresh manually.
