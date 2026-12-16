---
name: lightroom-classic-ai-selections
title: "AI selections for People, Objects and Landscape"
description: "AI masks can split detected features into separate editable groups and recalculate them across a batch."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Masking", "People", "Objects", "Landscape"]
sources:
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "What's New in Lightroom Classic 14.4, Mobile & Desktop (June 2025)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-06/"
---

# AI selections for People, Objects and Landscape

**Develop > Masking** (**Shift+W**) offers **Subject** for the main subject, **Background** for its surroundings and **Sky** for a separate sky estimate.

1. Choose **People**, click a detected thumbnail and select features such as hair and facial skin. Enable separate masks to assign different Texture values. Combined features share one set of controls.
2. Choose **Objects** and sketch inside a part with Brush Select or enclose it with Rectangle Select. Keep neighboring objects outside the hint. Refine the result with **Subtract > Brush**.

![People · Hair · Facial skin](./assets/controls.svg)

3. Choose **Landscape** to list detected elements such as water, vegetation and mountains. Select multiple elements and decide whether to create one mask or separate masks.
4. Select a series in the Filmstrip, click **Sync** and check **Masking**. AI components re-detect shapes on each target. If upstream edits change, open **AI Edit Status** and update outdated selections before refining fixed strokes.
