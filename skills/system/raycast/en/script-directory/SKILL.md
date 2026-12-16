---
name: raycast-script-directory
title: "Register a Script Command and its input fields"
description: "Expose a local script in Root Search with a title and up to three typed arguments."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Create Script Command", "Add Script Directory", "@raycast.argument1"]
sources:
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
  - title: "Script Commands · Raycast"
    url: "https://github.com/raycast/script-commands"
  - title: "Arguments · Raycast"
    url: "https://github.com/raycast/script-commands/blob/master/documentation/ARGUMENTS.md"
---

# Register a Script Command and its input fields

Expose a local script in Root Search with a title and up to three typed arguments.

1. Choose **Settings → Script Commands → Add Script Directory** and select the folder containing the scripts. Run **Create Script Command** for a language template.

2. For Bash, keep `#!/bin/bash` on line one. Use separate header comments `# @raycast.schemaVersion 1`, `# @raycast.title Show Label` and `# @raycast.mode compact`.

3. Add `# @raycast.argument1 {"type":"text","placeholder":"Label"}` on its own line. A Bash body such as `echo "$1"` prints the entered label.

![@raycast.title → Show Label in search · @raycast.argument1 → Label input · "$1" → First Bash argument](./assets/diagram.svg)

4. Number further fields `@raycast.argument2` and `@raycast.argument3`. A `password` masks input, while a `dropdown` needs a `data` array of `title` and `value` pairs.

5. Add `"optional":true` inside a field’s JSON to allow blanks. Otherwise Raycast waits for input. Local paths resolve from the script folder by default.

6. Save in the registered directory. Raycast detects metadata changes automatically. Search `Show Label`, fill the field and press `↩` to run the updated command.
