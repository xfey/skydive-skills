---
name: audition-preview-editor
title: "Preview Editor and effect bypass"
description: "Compare source and processed waveforms and audition a selection before applying effects."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Preview Editor", "Effects Rack", "Apply"]
sources:
  - title: "Using effects control in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/effects-controls.html"
  - title: "Working with waveform editor and applying effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
  - title: "Using the visual keyboard shortcuts and customizing shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# Preview Editor and effect bypass

The Preview Editor displays the predicted result of compatible Waveform processing while the source remains editable.

1. Open a file in **Waveform** and enable **Show Preview Editor** from the View menu or editor toolbar. Find the command in `Edit > Keyboard Shortcuts` if the button is hidden.

2. Select a passage and insert a compatible effect in `Window > Effects Rack`. Set **Process** to the selection to keep the surrounding audio untouched.

![Source · Original peaks · Preview Editor · Reduced peaks · Power · Bypass ↔ processed](./assets/diagram.svg)

3. Compare the same peaks in the source and preview panes. Adjust effect gain and watch where peak height or the shape of a transient changes.

4. Loop the selection. Toggle the slot **Power** for a single effect or the rack’s main **Power** for the whole chain. Match playback levels when judging tonal changes.

5. **Apply** writes the result into the waveform. For a standalone process effect use its own **Preview** and **Power** controls before applying.
