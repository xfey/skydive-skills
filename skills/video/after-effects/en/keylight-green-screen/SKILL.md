---
name: after-effects-keylight-green-screen
title: "Keylight matte refinement and spill suppression"
description: "Read Screen Matte, preserve semitransparent edges and separate edge cleanup from color correction."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Keylight, green screen, Screen Matte, Key Cleaner, Advanced Spill Suppressor]
sources:
  - title: "Keying effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/work-with-keying-effects/keying-effects.html"
  - title: "School of Motion • Green Screen Editing in After Effects"
    url: "https://schoolofmotion.com/blog/free-easy-green-screen-editing-how-to-make-transparent-backgrounds-after-effects"
  - title: "Video Copilot • Advanced Soft Keying"
    url: "https://www.videocopilot.net/tutorials/advanced_soft_keying/"
---

# Keylight matte refinement and spill suppression

Use a loose garbage mask to exclude unusable screen regions. Keep space around all moving edges and put a contrasting background below the keyed layer.

1. In `Window > Effects & Presets` search for **Keylight**. Apply the animation preset **Keylight + Key Cleaner + Advanced Spill Suppressor**. Leave the last effect off while sampling.

2. In **Keylight (1.2)** use the **Screen Colour** eyedropper to sample an evenly lit green or blue area close to the subject. Avoid edge pixels and shadows. Switch **View** to **Screen Matte**.

3. Expand **Screen Matte**. Raise **Clip Black** from **0** until the background is black. Lower **Clip White** from **100** until opaque areas are white. Preserve gray in fine detail and motion blur.

![Screen Matte with background noise, a balanced edge and clipped flyaway hair](./assets/matte.png)

4. Set **View > Intermediate Result** for the downstream effects. Toggle **Key Cleaner** to judge edge recovery and decrease **Additional Edge Radius** if hard contours soften.

5. Enable **Advanced Spill Suppressor** for residual screen color. Compare the result over light and dark backgrounds. If fine edges disappear on both, reduce **Clip Black** before adjusting spill.

![Keylight creates the matte, Key Cleaner recovers detail and spill suppression corrects color](./assets/pipeline.svg)
