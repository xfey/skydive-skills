---
name: audition-diagnostic-repair
title: "Diagnostics for clicks and clipped peaks"
description: "Scan individual events and distinguish impulse removal from clipped-waveform reconstruction."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Diagnostics", "DeClicker", "DeClipper", "Automatic Click Remover"]
sources:
  - title: "Diagnostics effects in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/diagnostics-effects-waveform-editor-only.html"
  - title: "Applying noise reduction techniques and restoration effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
---

# Diagnostics for clicks and clipped peaks

A click is a short impulse. A clipped peak has a run of samples flattened against a ceiling.

1. In Waveform open `Window > Diagnostics`. Pick **DeClicker** under **Effect**. In **Settings**, lower **Threshold** to detect more events. Higher **Complexity** increases processing.

2. Click **Scan**, select rows and use the magnifier to inspect transients. Choose **Repair** for those rows or right-click and **Create Markers** to flag them.

![DeClicker · Isolated impulses · DeClipper · Flat samples · Interpolation · Estimated peaks](./assets/diagram.svg)

3. For repeated real-time passes use `Noise Reduction/Restoration > Automatic Click Remover` in an Effects Rack. Diagnostics lets you exclude legitimate attacks individually.

4. For flat tops select **DeClipper** before DC correction. **Tolerance** of 1% includes peaks within 1% of maximum. Raise **Min. Clip Size** to skip short runs.

5. Allow headroom with **Gain**. Under **Interpolation**, use **Cubic** for speed or **FFT** for severe clipping. Scan again and repair the detected rows.
