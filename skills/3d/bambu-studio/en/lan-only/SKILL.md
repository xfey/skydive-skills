---
name: bambu-studio-lan-only
title: "LAN-only printer connection and storage"
description: "Connect by local discovery or access code and distinguish local transfers from cloud jobs."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["LAN Only", "Access Code", "Device", "Bind with Access Code", "Connect", "Storage"]
sources:
  - title: "Bambu Lab Wiki · How to enable LAN Mode on Bambu Lab printers"
    url: "https://wiki.bambulab.com/en/knowledge-sharing/enable-lan-mode"
  - title: "Bambu Lab Wiki · Remote Control & Monitoring"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/remote-control"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# LAN-only printer connection and storage

On a supported printer open network settings → **LAN Only**. Note the local IP address and **Access Code** displayed on the printer for pairing.

- In Studio open **Device** and expand the printer selector on the same local network. Choose the discovered printer and enter its current access code when requested.

- If discovery misses a reachable printer, choose **Bind with Access Code**, enter the printer IP and code, then **Connect**. A changed IP may require a new entry.

![Local discovery / IP + access code](./assets/controls.svg)

- Select the paired printer in the print dialog. LAN-only transfers stay on the local network. Cloud history and remote Handy control may be unavailable.

- **Device → Storage** browsing depends on firmware and network mode. If file browsing is unavailable, export a sliced file and use supported removable storage locally.
