---
name: premiere-pro-relink-offline-media
title: "Relink moved media across duplicate camera filenames"
description: "Use Last Path and timecode to keep repeated filenames on separate cards from linking to the wrong takes."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Link Media", "offline", "timecode", "media browser"]
sources:
  - title: "Link offline files in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/locate-and-link-offline-files.html"
  - title: "Manually locate and relink offline media in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/manually-locate-and-relink-offline-media.html"
  - title: "Reconnect full-resolution media to proxies in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/reconnect-full-resolution-media-to-proxies.html"
---

# Relink moved media across duplicate camera filenames

Both cameras recorded C001.mov. A filename match alone can replace a wide shot with a close-up of equal length.

1. In **Project**, select the offline items for one card. Right-click **Link Media**. Read **Last Path** through the card folder, e.g. CAM_B/03, before searching.
2. Under **Match File Properties**, keep **File Name** and **Extension**. Add **Media Start** if the recorded timecodes differ or **Tape Name** if the reels have distinct IDs.

![Compare paths before linking](./assets/match.svg)

3. Turn off automatic relinking for ambiguous names. Enable **Use Media Browser to locate files**, click **Locate**, navigate to CAM_B/03 and use **Search** within that folder.
4. Select the candidate and compare its first frame and duration against the slate and the expected take. Confirm, then relink the remaining unique matches on that card together.
5. Park on a repaired cut, target its video track and press **F** for **Match Frame**. If only a proxy is online, use **Proxy > Reconnect Full Resolution Media** to assign the original.

![Limit the search to one card](./assets/locate.svg)
