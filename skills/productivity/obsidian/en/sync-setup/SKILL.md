---
name: obsidian-sync-setup
title: "Obsidian Sync connections and selective syncing"
description: "Pair local vaults with one remote vault and choose which attachments, folders and settings travel to each device."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Sync", "Remote vault", "Selective sync", "Vault configuration sync"]
sources:
  - title: "Obsidian Help · Set up Obsidian Sync"
    url: "https://help.obsidian.md/sync/setup"
  - title: "Obsidian Help · Local and remote vaults"
    url: "https://help.obsidian.md/sync/vault-types"
  - title: "Obsidian Help · Sync settings and selective syncing"
    url: "https://help.obsidian.md/sync/settings"
---

# Obsidian Sync connections and selective syncing

Obsidian Sync requires a subscription. Each device works with a local folder paired to the same remote vault.

1. Sign in under `Settings > General` and enable `Settings > Core plugins > Sync`. Open `Settings > Sync > Remote vault > Choose`.

2. On the first device choose **Create new vault**. Set **Vault name**, **Region** and the encryption options. For end-to-end encryption, **Encryption password** unlocks the vault independently of your account password.

![One remote vault and two device-local copies](./assets/sync-setup.svg)

3. Select **Connect**, then **Unlock vault** if prompted. Before **Start syncing**, set **Selective sync** for file types and **Excluded folders**. Under **Vault configuration sync** choose settings such as **Hotkeys** or **Themes and snippets**.

4. On another device use **Open vault from Obsidian Sync** in the vault switcher and select the existing remote. Review exclusions per device. Restart Obsidian after changing configuration sync and inspect **Sync log** for transfers.
