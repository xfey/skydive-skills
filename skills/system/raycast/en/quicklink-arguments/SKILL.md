---
name: raycast-quicklink-arguments
title: "Build Quicklink queries and control URL encoding"
description: "Pass typed arguments or selected text into a URL without breaking its query string."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Quicklinks", "Query", "percent-encode", "raw"]
sources:
  - title: "Quicklinks · Raycast Manual"
    url: "https://manual.raycast.com/quicklinks"
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
---

# Build Quicklink queries and control URL encoding

Pass typed arguments or selected text into a URL without breaking its query string.

1. Open **Settings → Quicklinks → Add from Library** or run **Create Quicklink**. For a query field named Query, use `{argument name="Query"}`.

2. Enter `https://duckduckgo.com/?q={argument}` in **Link**. Set **Name**, then press `⌘↩`. Treat `{Query}` as shorthand when reading examples. Use the full named placeholder in the template.

3. Select the saved Quicklink, fill the argument and press `↩`. A URL like `https://github.com/{argument name="org"}/{argument name="repo"}` takes two inputs.

![Query → Input A B · {argument} → URL value A%20B · {argument | raw} → Keep A B intact](./assets/diagram.svg)

4. Quicklinks percent-encode values by default. A space becomes `%20`. The explicit modifier is `percent-encode`, as in `{clipboard | percent-encode}`. Avoid encoding the same value twice.

5. Use `{argument | raw}` to preserve separators in an intentional path such as `~/Documents/{argument | raw}`. A raw `&` in a URL can start another parameter.

6. For one input, enable **Pass Selected Text as Argument** in **Settings → Quicklinks** and invoke by hotkey. Alternatively embed `{selection}` directly.
