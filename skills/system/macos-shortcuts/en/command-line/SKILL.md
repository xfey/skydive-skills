---
name: macos-shortcuts-command-line
title: "Run shortcuts from Terminal with typed input and output"
description: "List, inspect and invoke a shortcut while preserving file input and selecting an output format."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["shortcuts run", "shortcuts view", "--input-path", "--output-type"]
sources:
  - title: "Run shortcuts from the command line · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-shortcuts-from-the-command-line-apd455c82f02/7.0/mac/26"
  - title: "Shortcut completion · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/shortcut-completion-apda9578f70f/7.0/mac/26"
---

# Run shortcuts from Terminal with typed input and output

List, inspect and invoke a shortcut while preserving file input and selecting an output format.

1. In Terminal use `shortcuts list` or `shortcuts list --folders`. Use `shortcuts list -f "Folder"` for a custom folder only.

2. Run `shortcuts view "Convert"` to inspect the named shortcut in the editor. Expose the result with **Stop and Output** if the final card produces nothing.

3. Use `shortcuts run "Convert" -i input.png -o output.jpg` with the actual shortcut name. Supply multiple paths after `-i` to pass a list.

![Input path — -i input.png → shortcuts run — Shortcut Input → Output path — -o output.jpg](./assets/diagram.svg)

4. A piped path string arrives as text. For output to a pipe omit `-o` and use `--output-type public.jpeg` to request JPEG data.

5. A dialog pauses the command until answered. Check `echo $?` immediately afterward for status 0 on success or 1 on failure.
