---
name: after-effects-premiere-dynamic-link
title: "Premiere Dynamic Link and Render and Replace"
description: "Link Premiere clips to a composition and switch between live updates and rendered playback."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Dynamic Link", "Premiere", "Edit Original", "Render and Replace"]
sources:
  - title: "Use Dynamic Link with After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-other-applications/work-with-dynamic-link/dynamic-link-effects.html"
---

# Premiere Dynamic Link and Render and Replace

Use matching major versions of After Effects and Premiere. Keep the linked project at a stable path.

1. In Premiere, select a clip or contiguous clips in the Timeline. **Control-click** the selection (Windows **right-click**) and choose **Replace With After Effects Composition**.

2. In After Effects save the AEP beside the edit project. The new composition inherits sequence settings. Check the first and last frames before timing the composite.

![Linked shot · Premiere cut · AE composition · Rendered clip](./assets/diagram.svg)

3. Add the composite layers inside that comp. Save with **Cmd+S** (Windows **Ctrl+S**) and return to Premiere. The linked clip updates in the cut.

4. For revisions select the linked clip in Premiere and use `Edit > Edit Original`. Edit the same composition to keep all its linked uses synchronized.

5. For expensive shots choose `Clip > Render and Replace` in Premiere. Before the next live revision choose `Clip > Restore Unrendered` to return to the link.
