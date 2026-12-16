---
name: macos-finder-connect-server
title: "Connect to SMB and WebDAV volumes"
description: "Choose a server address format, authenticate and mount a specific network share."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Connect to Server", "SMB", "WebDAV", "AFP"]
sources:
  - title: "Connect your Mac to shared computers and servers · Apple Support"
    url: "https://support.apple.com/guide/mac-help/connect-mac-shared-computers-servers-mchlp1140/26/mac/26"
  - title: "Servers and shared computers you can connect to · Apple Support"
    url: "https://support.apple.com/guide/mac-help/servers-shared-computers-connect-mac-mchlp3015/mac"
  - title: "Connect to or disconnect from a WebDAV server · Apple Support"
    url: "https://support.apple.com/guide/mac-help/connect-disconnect-a-webdav-server-mac-mchlp1546/mac"
---

# Connect to SMB and WebDAV volumes

Choose a server address format, authenticate and mount a specific network share.

1. `Go > Connect to Server` (`⌘K`) opens **Server Address**. For discoverable computers use `Go > Network` (`⇧⌘K`) and select **Connect As**.

2. Enter `smb://host/share` using the server’s DNS name or IP address and the share name. Use `smb://host` to choose a volume after authentication.

3. For WebDAV use the service’s full URL, such as `https://host/dav/`. Preserve the supplied path and scheme. A website’s ordinary browsing URL may lack a WebDAV endpoint.

![SMB → smb://host/share · WebDAV → https://host/dav/ · Legacy AFP → afp://host/volume](./assets/diagram.svg)

4. `afp://host/volume` is a legacy AFP address. Use it only with an older compatible client and server. For current Mac file sharing, obtain the SMB address.

5. Click **Connect**. Choose **Registered User** with the remote account or **Guest** if allowed. Select a shared folder or volume if prompted.

6. The mount appears under **Locations**. Close files and click the eject button beside the server to disconnect. Reconnect WebDAV after changing network settings.
