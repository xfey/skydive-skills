---
name: affinity-photo-resource-manager
title: "Embedded files and linked resource updates"
description: "Control placement policy, repair missing links and collect external files with Resource Manager."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Linked resources", "Embed", "Relink", "File", "Resource Manager", "Update"]
sources:
  - title: "Affinity Photo 2 · Embedding vs linking"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Media/embeddingVsLinking.html"
  - title: "Affinity Photo 2 · Placing content"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Media/placeImages.html"
  - title: "Affinity Photo 2 · Resource Manager"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Media/resourceManager.html"
---

# Embedded files and linked resource updates

Control placement policy, repair missing links and collect external files with Resource Manager.

1. In **File > New**, set **Image placement policy** to **Prefer Embedded** for self-contained copies or **Prefer Linked** for external originals. Use **File > Place** to insert them.

2. Open **Window > Resource Manager**. For a **Modified** resource use **Update**. **Settings > General** can update linked resources automatically after external edits.

![Embedded files and linked resource updates · File · Resource Manager · Update](./assets/controls.svg)

3. For **Missing** entries use **Relink** to point to the new location. Use **Replace** for different content. **Locate** finds the placed instance in the document.

4. **Embed** stores the current copy internally. **Make Linked** writes it out to a chosen folder. **Collect** gathers linked files for transfer. Save the document with the collected resources.
