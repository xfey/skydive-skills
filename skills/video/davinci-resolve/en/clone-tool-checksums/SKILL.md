---
name: davinci-resolve-clone-tool-checksums
title: "Clone Tool destinations and checksum verification"
description: "Copy a source folder to multiple volumes and verify each copy with a destination report."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Clone Tool", "Media Storage", "checksum", "SHA 256"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 370–371"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=370"
---

# Clone Tool destinations and checksum verification

The Clone Tool duplicates the source hierarchy before ingest. Each job can write to several destinations and report verification separately.

1. On Media (**Shift+2**), click `Clone` on the Media Pool toolbar → `Add Job`. Drag a volume or folder from Media Storage into `Drop source here`.

2. Drag each output folder to `Drop destination here`. Alternatively right-click a folder in Media Storage → `Set As Clone Destination`. Add destinations to the same job for identical copies.

3. Enable `Preserve Folder Name` in the Clone Tool options to retain the top-level source name. Internal subfolder structure is preserved either way.

![One source job branches to two destinations with separate reports](./assets/diagram.svg)

4. In the options menu choose `Checksum`. MD5, SHA 256 and SHA 512 compare hashes of originals and copies. Stronger hash options can extend the job time.

5. Click `Clone`. Read the checksum report at the root of **each** destination volume. A match on one volume verifies only that copy.
