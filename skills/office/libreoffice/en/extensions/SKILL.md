---
name: libreoffice-extensions
title: "Extension scope and updates"
description: "Manage OXT packages and distinguish user, shared and bundled extensions."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Extensions", "OXT", "Updates"]
sources:
  - title: "Extension Manager"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/packagemanager.html"
  - title: "Configuring LibreOffice"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/configure_overview.html"
---

# Extension scope and updates

Open `Tools > Extensions`. In 26.2 use `⌘⌥E` (`Ctrl+Alt+E`). Expand an entry to see its version and available actions.

1. Use **Add** to select an `.oxt` file. If prompted, select the current user or all users. Shared installation requires write access.

2. Filter the list by installation scope. Bundled components can have fewer actions than user-installed packages.

![Add · Scope · Disable](./assets/extensions.svg)

3. Check for updates from the manager. Select the packages to update and review any dependency or license prompts.

4. Disable an extension to suspend its commands while retaining the package. Remove uninstalls it. Restart if requested.
