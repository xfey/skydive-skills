---
name: zotero-webdav-files
title: "WebDAV verification and personal file sync"
description: "Configure a WebDAV endpoint, avoid a doubled directory and keep group files on Zotero Storage."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["WebDAV", "Verify Server", "File Syncing"]
sources:
  - title: "Zotero · Sync"
    url: "https://www.zotero.org/support/preferences/sync"
  - title: "Zotero · Syncing"
    url: "https://www.zotero.org/support/sync"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# WebDAV verification and personal file sync

Under **Settings > Sync > File Syncing**, enable attachment sync for **My Library** and select **WebDAV**. Keep Zotero account sync enabled for the database records.

1. Choose the correct protocol, normally HTTPS. Enter the provider’s WebDAV host and path in **URL**. If the protocol is selected separately, omit it from the text box.

2. Zotero appends `/zotero` to the configured location. If the desired folder is `dav.example.org/files/zotero`, supply `dav.example.org/files` as the base.

![Zotero account → Records + notes · WebDAV /zotero → Personal files · Zotero Storage → Group files](./assets/webdav-files.svg)

3. Enter the WebDAV username and provider password or app password. Click **Verify Server** and approve creation of the requested Zotero directory if prompted. Then run sync.

4. Repeat the provider settings on each computer. A successful check verifies connectivity. Group libraries still require Zotero Storage and the group’s file permissions.
