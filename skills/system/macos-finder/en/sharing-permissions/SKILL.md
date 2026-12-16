---
name: macos-finder-sharing-permissions
title: "Ownership and enclosed-item permissions"
description: "Set user access, transfer ownership and distinguish a folder edit from a recursive change."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Sharing & Permissions", "Apply to enclosed items", "Owner"]
sources:
  - title: "Change permissions for files, folders, or disks · Apple Support"
    url: "https://support.apple.com/guide/mac-help/change-permissions-for-files-folders-or-disks-mchlp1203/26/mac/26"
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
---

# Ownership and enclosed-item permissions

Set user access, transfer ownership and distinguish a folder edit from a recursive change.

1. `File > Get Info` (`⌘I`) opens **Sharing & Permissions** near the bottom. Expand it, click the lock and authenticate if needed.

2. Select a user or group under **Name**, or use **+** to add one. In **Privilege** choose **Read & Write**, **Read only** or **No Access** as available.

3. For a folder, **Write only (Drop Box)** lets users deposit items without browsing its contents. The owner can open the folder.

![Read only → View · Read & Write → View and modify · Write only → Deposit into folder](./assets/diagram.svg)

4. For ownership, select the intended user and choose `Action (…) > Make [user name] the owner`. Granting Read & Write alone leaves ownership unchanged.

5. A change on the folder alone can leave existing child permissions intact. `Action > Apply to enclosed items` propagates settings through the contents and can replace individual exceptions.

6. Before closing Info, **Revert changes** in the Action menu can undo edits to the item. Keep a record of child exceptions before propagation, since this cannot reliably rebuild them.
