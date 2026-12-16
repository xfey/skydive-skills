---
name: lightroom-classic-match-total-exposures
title: "Match Total Exposures and relative corrections"
description: "Match Total Exposures compensates for changes in shutter speed, aperture and ISO using one edited reference."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Match Total Exposures", "Exposure", "Quick Develop"]
sources:
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "Use the Quick Develop panel in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/using-quick-develop-panel.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# Match Total Exposures and relative corrections

**Develop > Basic > Exposure** sets the reference brightness. Use captures of the same lighting with intact shutter, aperture and ISO metadata.

1. Keep that frame active. Hold **Cmd** (Windows **Ctrl**) to add targets in the Filmstrip. The brightest selection cell remains the reference.
2. Choose **Settings > Match Total Exposures** or **Cmd+Option+Shift+M** (Windows **Ctrl+Alt+Shift+M**). Library offers **Photo > Develop Settings > Match Total Exposures**.

![1/125 s · 0 EV · 1/250 s · −1 EV · Add 1 EV](./assets/controls.svg)

3. At equal aperture and ISO, 1/250 s receives half the light of 1/125 s. Expect about **+1 EV** relative to the reference setting. Syncing Exposure directly gives both frames the same slider value.
4. The calculation cannot measure a change in illumination or flash output. Group those frames separately. In Grid, **Quick Develop > Exposure** arrows offset the selection while preserving differences.
