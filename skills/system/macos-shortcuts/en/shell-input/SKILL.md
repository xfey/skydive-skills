---
name: macos-shortcuts-shell-input
title: "Run Shell Script through stdin or arguments"
description: "Select a shell, preserve argument boundaries and capture standard output."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Run Shell Script", "stdin", "Arguments", "Run as Administrator"]
sources:
  - title: "Advanced Shortcuts settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/advanced-shortcuts-settings-apdfeb05586f/7.0/mac/26"
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
  - title: "Navigate the action list · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/navigate-the-action-list-apdc33e4f4da/7.0/mac/26"
---

# Run Shell Script through stdin or arguments

Select a shell, preserve argument boundaries and capture standard output.

1. Open `Shortcuts > Settings > Advanced > Allow Running Scripts`. Search for **Run Shell Script** and expand the action.

2. Choose **Shell**, for example `/bin/zsh`, and bind **Input** to a variable. Use absolute paths for tools outside the default command search path.

3. Set **Pass Input** to **to stdin** for a text stream. The command `cat` echoes that stream, while `wc -l` counts newline characters.

![Shell — /bin/zsh · to stdin — cat · as arguments — "$1"   "$@"](./assets/diagram.svg)

4. Choose **as arguments** for separate items. In zsh, `"$1"` addresses the first item and `printf '%s\n' "$@"` prints each argument on its own line, preserving spaces.

5. The next action receives stdout. **Run as Administrator** requests elevated authorization for the script. Leave it off for user-level file and text operations.
