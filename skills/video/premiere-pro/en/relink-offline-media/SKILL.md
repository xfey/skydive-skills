---
name: premiere-pro-relink-offline-media
title: "Link Media: Path Search, Matching Properties and Relinking"
description: "Use timecode, reel identity and folder scope to distinguish offline files with duplicate names."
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

# Link Media: Path Search, Matching Properties and Relinking

**Link Media** changes the file referenced by a project item. Every edit using that item follows the new path.

1. Select offline items in **Project** and right-click **Link Media**. Read **Last Path** to group files by their previous folder or card.

2. Under **Match File Properties**, keep **File Name** and **Extension**. Add **Media Start** if the recorded timecodes differ or **Tape Name** if the reels have distinct IDs.

![Compare paths before linking](./assets/match.svg)

3. Disable **Relink others automatically** for ambiguous names. Enable **Use Media Browser to locate files** and click **Locate**. Restrict **Search** to the corresponding folder.

4. Compare start frame and duration before confirming a match. Automatic relinking is useful when the remaining files have unique matching properties and the same relative layout.

5. Park on a repaired cut, target its video track and press **F** for **Match Frame**. If only a proxy is online, use **Proxy > Reconnect Full Resolution Media** to assign the original.

![Limit the search to one card](./assets/locate.svg)
