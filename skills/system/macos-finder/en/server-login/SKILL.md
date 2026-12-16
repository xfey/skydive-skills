---
name: macos-finder-server-login
title: "Server favorites, Keychain and login mounts"
description: "Save a share address, remember a login and reconnect a volume automatically at sign-in."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Favorite Servers", "Keychain", "Open at Login"]
sources:
  - title: "Connect your Mac to shared computers and servers · Apple Support"
    url: "https://support.apple.com/guide/mac-help/connect-mac-shared-computers-servers-mchlp1140/26/mac/26"
  - title: "Open items automatically when you log in · Apple Support"
    url: "https://support.apple.com/guide/mac-help/open-items-automatically-when-you-log-in-mh15189/mac"
---

# Server favorites, Keychain and login mounts

Save a share address, remember a login and reconnect a volume automatically at sign-in.

1. In `Go > Connect to Server` (`⌘K`), enter `smb://host/share` and click **+** to add it to **Favorite Servers**. Include the share to avoid a volume picker later.

2. Select a saved address and click **Connect**. The pop-up beside the address also lists recent connections. Removing a favorite only removes that saved address.

3. Sign in as **Registered User**. When offered, select **Remember this password in my keychain** to reuse those credentials from this Mac account.

![Favorite Servers → Address · Keychain → Saved sign-in · Open at Login → Connection attempt](./assets/diagram.svg)

4. With the share mounted, open `System Settings > General > Login Items & Extensions > Open at Login`. Click **+**, choose the mounted server volume and click **Add**.

5. This requests a connection at login. If the network or VPN becomes available later, reconnect from `⌘K`. Use the same host spelling when recalling stored credentials.

6. To stop automatic mounting, select the login item and click **−**. To disconnect the current session, eject the volume in Finder. The two controls work independently.
