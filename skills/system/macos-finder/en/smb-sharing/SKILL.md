---
name: macos-finder-smb-sharing
title: "Publish a folder with SMB File Sharing"
description: "Choose a shared directory and per-user access, then connect from another Mac using Finder."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["File Sharing", "Shared Folders", "SMB"]
sources:
  - title: "Set up file sharing · Apple Support"
    url: "https://support.apple.com/guide/mac-help/set-up-file-sharing-on-mac-mh17131/26/mac/26"
  - title: "Set up SMB file sharing · Apple Support"
    url: "https://support.apple.com/guide/mac-help/set-up-smb-file-sharing-on-mac-mh14107/26/mac/26"
---

# Publish a folder with SMB File Sharing

Choose a shared directory and per-user access, then connect from another Mac using Finder.

1. On the host open `System Settings > General > Sharing`, click the info button beside **File Sharing** and enable File Sharing.

2. Under **Shared Folders**, click **+**, select a folder and click **Open**. Use **−** to stop sharing a listed folder while keeping its files.

3. Select that folder before using **+** under **Users**. Choose a user or group and assign **Read Only** or **Read & Write**. Check the **Everyone** entry separately.

![Shared Folders → Choose directory · Users → Set access per account · Client Finder → ⌘K → smb://host/share](./assets/diagram.svg)

4. Open **Options** and enable **Share files and folders using SMB**. For Windows clients, enable the required accounts under **Windows File Sharing** and confirm their passwords.

5. Control-click a folder in Shared Folders and choose **Advanced Options** to manage guest access or require SMB encryption for that share.

6. In Finder on another Mac choose `Go > Connect to Server` (`⌘K`). Enter the displayed `smb://` address, connect as a registered user and select the share.
