---
name: indesign-black-overprint
title: "Black, rich black, registration and overprint"
description: "Choose the right plates for black objects and distinguish default black overprinting from manual attributes."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Black", "Registration", "Rich Black", "Overprint Preview", "Attributes"]
sources:
  - title: "Swatch types"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/define-and-manage-color-assets/swatch-types.html"
  - title: "Overprint strokes and fills"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/overprint-strokes-and-fills.html"
  - title: "Change the black overprint setting"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/change-the-black-overprint-setting.html"
  - title: "About overprinting"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/about-overprinting.html"
---

# Black, rich black, registration and overprint

Knockout removes the underlying ink in the overlap. Overprint retains underlying inks on other plates.

1. **Swatches.** In `Window > Color > Swatches`, [Black] is K100. Rich black adds process inks for larger solids using the printer’s recipe. [Registration] prints on every plate, including spots. Reserve it for registration marks.

2. **Automatic.** In `InDesign > Preferences > Appearance of Black` (Windows `Edit > Preferences`), **Overprint [Black] Swatch at 100%** applies to that swatch at full strength. Tints and separately defined blacks are outside this rule.

![Knockout · K hidden · Cyan plate has a hole · Overprint · K hidden · Cyan plate remains solid](./assets/black-overprint.svg)

3. **Manual.** Use `Window > Output > Attributes` to set Overprint Fill and Overprint Stroke independently. Manual attributes persist if the default black preference changes. Overprinting a zero-ink white object can make it disappear.

4. **Simulate.** Toggle `View > Overprint Preview` with `⌘⌥⇧Y` (`Ctrl+Alt+Shift+Y`). Hide the black plate in Separations Preview. A hole in the underlying plate indicates knockout.
