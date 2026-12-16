---
name: macos-shortcuts-url-schemes
title: "Shortcuts URL schemes and x-callback-url"
description: "Open an editor, run a named shortcut with input or return text to the calling app."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Open URLs", "run-shortcut", "x-callback-url"]
sources:
  - title: "Open, create, and run a shortcut · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/open-create-and-run-a-shortcut-apda283236d7/7.0/mac/26"
  - title: "Run a shortcut from a URL · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-a-shortcut-from-a-url-apd624386f42/7.0/mac/26"
  - title: "Use x-callback-url · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-x-callback-url-apdcd7f20a6f/7.0/mac/26"
---

# Shortcuts URL schemes and x-callback-url

Open an editor, run a named shortcut with input or return text to the calling app.

1. Build a link in **URL** and pass it to **Open URLs**. Use `shortcuts://create-shortcut` for a blank editor or `shortcuts://open-shortcut?name=My%20Tool` to edit by name.

2. To invoke from another app use `shortcuts://run-shortcut?name=My%20Tool&input=text&text=A%26B`. The received **Shortcut Input** is `A&B`.

3. Change to `input=clipboard` to read the clipboard. In this mode the `text` parameter is ignored.

![open-shortcut — Open editor · run-shortcut — input=text · x-success — result=…](./assets/diagram.svg)

4. For callbacks use `shortcuts://x-callback-url/run-shortcut` with the same query and append an encoded `x-success` URL. It receives the text output in `result`.

5. Set `x-cancel` for cancellation and `x-error` for failures with `errorMessage`. For structured data between two shortcuts use **Run Shortcut**.
