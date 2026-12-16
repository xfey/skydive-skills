---
name: obsidian-vault-switcher
title: "Vault switcher, separate settings and folder moves"
description: "Register an existing folder, switch independent vaults and relocate a closed vault through its manager."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Manage vaults", "Open folder as vault", "Move vault...", ".obsidian"]
sources:
  - title: "Obsidian Help · Manage vaults"
    url: "https://help.obsidian.md/manage-vaults"
  - title: "Obsidian Help · Configuration folder"
    url: "https://help.obsidian.md/configuration-folder"
  - title: "Obsidian Help · How Obsidian stores data"
    url: "https://help.obsidian.md/data-storage"
---

# Vault switcher, separate settings and folder moves

A vault is a folder with its own link index, search scope and configuration. Multiple windows can represent different vaults.

1. Click the vault name at bottom left and choose **Manage vaults...** or run **Manage vaults** via `⌘P` (`Ctrl+P`). Select a listed vault to open or focus its window.

2. Use **Create new vault** for an empty folder. For an existing Markdown collection use `Open folder as vault > Open` and select the containing folder.

![Two vault roots with independent configuration](./assets/vault-switcher.svg)

3. Each root normally contains its own hidden `.obsidian/` folder with settings, plugin state and layouts. Opening a folder as a vault indexes it in place.

4. Keep the manager open and close the target vault window. Use its ⋯ menu for **Rename vault...** or **Move vault...**. **Remove from list** forgets the entry while leaving the folder on disk.
