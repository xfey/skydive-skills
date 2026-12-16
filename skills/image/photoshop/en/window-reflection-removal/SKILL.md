---
name: photoshop-window-reflection-removal
title: "Camera Raw Reflection Removal strength and quality"
description: "Compare both ends of Reflection Removal and protect genuine scene detail with an independent raw rendering."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Camera Raw, Reflection Removal, glass, Distraction Removal]
sources:
  - title: "How to Remove Reflections in Adobe Camera Raw: Step-by-Step Guide | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/ai-and-generative-features/remove-reflections.html"
  - title: "Open, process, and save images in Adobe Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "How to Remove Reflections from glass in Photoshop with ai Reflection Removal - PhotoshopCAFE"
    url: "https://photoshopcafe.com/reflection-removal-in-photoshop/"
---

# Camera Raw Reflection Removal strength and quality

Apply Reflection Removal before tonal edits. It separates broad reflections on glass in raw and non-raw files. Clipped highlights contain little recoverable detail.

1. Open the raw photo through `File > Open`. Hold **Shift** and choose **Open Object**. Choose `Layer > Smart Objects > New Smart Object via Copy` and double-click the upper thumbnail.
2. In Camera Raw open **Remove > Distraction Removal > Reflections** and enable **Apply**. Use **Quality > Preview** for a quick separation.
3. Compare **0** with **+100** and **−100**. Normally the positive end shows the view through glass and the negative end shows the reflection. If the two are reversed, use the opposite end.

![Reflection slider · −100 · Reflection, 0 · Original, +100 · View](./assets/diagram.svg)

4. Choose **Standard** for screen review or **Best** for full resolution. Move the slider toward zero if fine detail disappears, then click **OK**.
5. Add a white layer mask to the corrected object. Paint black where the separation removed real detail to reveal the unprocessed copy locally.

![Processing quality · Preview, Standard, Best](./assets/settings.svg)
