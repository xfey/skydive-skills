---
name: affinity-photo-focus-merge-sources
title: "Focus Merge and aligned source repair"
description: "Combine depth slices and replace focus-transition artifacts from a specific aligned exposure."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Sources", "Clone Brush", "Near", "Far", "Focus Merge"]
sources:
  - title: "Affinity Photo 2 · Focus merging images"
    url: "https://affinity.help/photo2/en-US.lproj/pages/FocusMerging/focusmerging.html"
  - title: "Affinity Photo 2 · Focus merge source cloning"
    url: "https://affinity.help/photo2/en-US.lproj/pages/FocusMerging/focusmerge_sourcecloning.html"
  - title: "Affinity Photo 2 · Sources panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/sourcesPanel.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Focus Merge and aligned source repair

Combine depth slices and replace focus-transition artifacts from a specific aligned exposure.

1. Use **File > New Focus Merge > Add** to load a series with overlapping focus depths and consistent framing. Click **OK** to align frames and blend sharp regions.

2. The **Sources** panel lists the composite and its inputs. At an ambiguous depth edge press **K** for **Clone Brush Tool** and enable the eye icon **Toggle source preview**.

![Focus Merge and aligned source repair · Near · Far · Focus Merge](./assets/controls.svg)

3. Click source rows to find the frame where the required boundary is sharp and unobstructed. Keep that row selected and switch preview off to return to the merge.

4. Use the aligned brush preview to paint only the faulty transition. Change the source row when the next region needs a different focus distance. Resize the brush with **[** and **]**.
