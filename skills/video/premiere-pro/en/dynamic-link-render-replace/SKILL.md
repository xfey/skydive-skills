---
name: premiere-pro-dynamic-link-render-replace
title: "Dynamic Link: Linked Compositions, Render and Replace, Restore"
description: "Switch between a live After Effects composition and a rendered intermediate with optional alpha."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Dynamic Link", "After Effects", "Render and Replace", "alpha"]
sources:
  - title: "Replace clips with After Effects compositions in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/replace-clips-with-a-dynamically-linked-after-effects-composition.html"
  - title: "Share assets between After Effects and Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/share-assets-between-after-effects-and-premiere-using-dynamic-link.html"
  - title: "Render and replace media in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/render-and-replace-media-in-a-sequence.html"
  - title: "Restore unrendered clips in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/replace-rendered-clips-with-original-media.html"
  - title: "How to Mask and Rotoscope Like a Pro: A Premiere Pro and After Effects Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2024/8/30/easy-roundtrip-workflow-rotoscope-masking-from-premiere-pro-to-after-effects"
---

# Dynamic Link: Linked Compositions, Render and Replace, Restore

A linked composition reads the saved After Effects project. Rendering substitutes a media file until the link is restored.

1. Use matching major versions of Premiere and After Effects. Select timeline clips and right-click **Replace With After Effects Composition** to create a composition from the selection.

2. Save the .aep with **Cmd+S** (Windows **Ctrl+S**) to update Premiere. For an existing comp use **File > Adobe Dynamic Link > Import After Effects Composition**.

![Replace a shot with a linked composition](./assets/link.svg)

3. Select the linked comp in Premiere and choose **Clip > Render and Replace**. Set a dedicated location. For transparent graphics choose **GoPro CineForm with Alpha** to retain the layer below.

4. For an opaque shot use a matching intermediate preset. Enable **Include Video Effects** only for effects you intend to bake in. Those controls become unavailable on the render.

5. For a revision choose **Clip > Restore Unrendered**, edit and save the original AE composition, then render again. Keep the .aep and its footage with the project.

![Switch between playback and revision](./assets/restore.svg)
