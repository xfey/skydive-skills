---
name: audition-sound-remover
title: "Sound Remover models and refinement passes"
description: "Learn the pattern of an identifiable sound and suppress repeated occurrences in a longer selection."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Sound Remover", "Learn Sound Model", "FFT"]
sources:
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "Working with waveform editor and applying effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
---

# Sound Remover models and refinement passes

Sound Remover learns a changing pattern. A steady background is usually easier to describe with a noise print.

1. In Waveform isolate the unwanted sound and open `Effects > Noise Reduction/Restoration > Sound Remover (process)`. Click **Learn Sound Model**.

2. Reselect the full interval containing the repetitions. Save the model if the same sound recurs in another file.

![Learn Sound Model · Isolated pattern · Target selection · Repeated matches · Refine · Retained bands](./assets/diagram.svg)

3. **Sound Model Complexity** (1–100) describes the unwanted pattern. **Content Complexity** (5–100) describes the mixture being searched.

4. Increase **Sound Refinement Passes** for a more detailed model. Increase **Content Refinement Passes** to repeat the search in the mix. Both cost processing time.

5. Use **Enhance for Speech** when speech overlaps the model. Increase **Enhanced Suppression** only while wanted harmonics survive the preview, then **Apply**.
