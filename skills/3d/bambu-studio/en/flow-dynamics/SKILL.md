---
name: bambu-studio-flow-dynamics
title: "Flow Dynamics and pressure advance K"
description: "Select a K factor from line or corner transitions and bind it to the correct filament."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calibration", "Flow Dynamics", "Manual Calibration", "Pattern", "Line", "From k Value"]
sources:
  - title: "Bambu Lab Wiki · Flow Dynamics Calibration"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/calibration_pa"
  - title: "BambuStudio · CalibrationWizardPresetPage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardPresetPage.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Flow Dynamics and pressure advance K

**Calibration → Flow Dynamics → Manual Calibration**. Select the connected printer, nozzle, bed type and filament. K compensates pressure changes during acceleration and braking.

- Choose **Pattern** for corners or **Line** for width transitions. Set **From k Value**, **To k Value** and **Value step**. A 0.002 step can refine a narrow interval.

- **Calibrate** sends the test. Compare printed labels and choose the corner without bulging or thinning, or the line with the most uniform width through speed changes.

![Corner buildup / Even transition](./assets/controls.svg)

- Enter **Factor K**, name the record and choose **Finish**. In **Device**, open the filament slot and select the saved pressure advance profile where supported.

- **Auto-Calibration** availability depends on printer and nozzle. A pre-print automatic calibration can supersede a saved K for that job. Use manual mode to compare stored values.
