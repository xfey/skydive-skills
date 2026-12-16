---
name: after-effects-keylight-green-screen
title: "Key green screen while preserving fine hair"
description: "Read Keylight’s Screen Matte, refine compressed edges with Key Cleaner and suppress reflected green separately."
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

# Key green screen while preserving fine hair

Place the new background below the green-screen shot. Draw a loose mask on the shot to exclude light stands and uneven screen edges, leaving room for motion.

1. In `Window > Effects & Presets` search for **Keylight**. Apply the animation preset **Keylight + Key Cleaner + Advanced Spill Suppressor**. Leave the last effect off while sampling.
2. In **Keylight (1.2)** click the **Screen Colour** eyedropper and sample representative green near the subject, clear of hair and shadows. Set **View** to **Screen Matte**.
3. Expand **Screen Matte**. Raise **Clip Black** from **0** until specks in the background vanish. Lower **Clip White** from **100** until the solid body is white. Keep gray in moving hair and motion blur.

![Screen Matte with background noise, a balanced edge and clipped flyaway hair](./assets/matte.png)

4. Return **View** to **Intermediate Result** so the downstream effects handle the edge and spill. Toggle **Key Cleaner** to compare strands. If it softens a sharp collar, reduce **Additional Edge Radius**.
5. Enable **Advanced Spill Suppressor** only if green remains on edges. Compare against both a light and dark background. If hair disappears on both, ease back **Clip Black**.

![Keylight creates the matte, Key Cleaner recovers detail and spill suppression corrects color](./assets/pipeline.svg)
