---
name: powertoys-run-files
title: "Launch programs, files and VS Code workspaces in Run"
description: "Separate indexed file search, application arguments and recently opened development locations."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerToys Run", "Windows Search", "VS Code Workspaces"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/run"
---

# Launch programs, files and VS Code workspaces in Run

Separate indexed file search, application arguments and recently opened development locations.

1. Press **Alt+Space**. Use `?` followed by a filename for Windows Search or `. code` to restrict matches to installed programs.

2. Use **Ctrl+Shift+E** on an app or file to open its containing folder. **Ctrl+C** copies the selected file or folder path.

3. For the Program plugin, separate arguments with `--`, as in `. Visual Studio Code -- C:\src`. Quote a path containing spaces.

![File — ? + name → Program — . code → VS Code — { + path fragment](./assets/diagram.svg)

4. Type `{` followed by a path fragment to search **Visual Studio Code Workspaces**. Matches include previously opened workspaces, remote machines and containers.

5. Use **Tab** to reach result actions. For programs **Ctrl+Shift+Enter** runs elevated and **Ctrl+Shift+U** opens as a different user.
