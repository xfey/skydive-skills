---
name: bambu-studio-flow-rate
title: "Flow Rate calibration and ratio refinement"
description: "Read coarse and fine top-surface samples and save a calibrated filament preset."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calibration", "Flow Rate", "Manual Calibration", "Complete Calibration", "Calibration1", "Calibration2"]
sources:
  - title: "Bambu Lab Wiki · Flow Rate Calibration"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/calibration_flow_rate"
  - title: "BambuStudio · CalibrationWizardSavePage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardSavePage.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Flow Rate calibration and ratio refinement

**Calibration → Flow Rate → Manual Calibration → Complete Calibration**. Select nozzle, plate and filament. The flow ratio scales steady extrusion throughout the print.

- Start **Calibration1**. Inspect the middle of each printed patch under grazing light. Gaps suggest too little material and raised furrows suggest too much.

- Select the smoothest closed sample by its signed label. A +5% sample at 0.95 yields 0.95 × 1.05 = 0.9975. Studio computes the updated ratio.

![Underfilled tracks / Closed, even surface](./assets/controls.svg)

- Continue to **Calibration2** for finer steps near that result, or choose **Skip Calibration2**. Compare the second set relative to the new baseline.

- Name the filament preset and choose **Finish**. Select that preset in Prepare and confirm **Flow ratio**. A pressure advance K record separately handles speed transitions.
