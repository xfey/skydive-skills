---
name: powertoys-hosts-editor
title: "Filter and toggle Hosts File Editor entries"
description: "Map names to addresses, handle loopback duplicates and retain session backups."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Hosts File Editor", "Active entries", "Hosts backups"]
sources:
  - title: "Hosts File Editor · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/hosts-file-editor"
---

# Filter and toggle Hosts File Editor entries

Map names to addresses, handle loopback duplicates and retain session backups.

1. Choose **PowerToys Settings > Hosts File Editor > Open Hosts File Editor**. **Open as administrator** permits editing. Otherwise the file opens read-only.

2. Select **New entry**, enter an IP address, host name and optional comment. Set **Active** and select **Add**. Switch off Active to keep a mapping without applying it.

3. Use the filter icon to narrow entries by **Address**, **Hosts** or **Comment**. Check other matches for the same name before changing its mapping.

![Entry — Address + host → Filter — Name or comment → Backup — First session save](./assets/diagram.svg)

4. **Consider loopback addresses as duplicates** groups `127.0.0.1` and `::1` for the same host. Placement and encoding options control how entries are written.

5. With backups enabled the first save in a session creates a copy under `%SystemRoot%\System32\drivers\etc` by default. Set automatic cleanup by count or age and count.
