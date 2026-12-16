---
name: powertoys-display-controls
title: "Control monitor brightness and inputs with Power Display"
description: "Link selected displays, tune wheel increments and recover missing monitor controls."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Power Display", "DDC/CI", "Linked brightness"]
sources:
  - title: "Power Display · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/power-display"
  - title: "PowerDisplayProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/PowerDisplayProperties.cs"
---

# Control monitor brightness and inputs with Power Display

Link selected displays, tune wheel increments and recover missing monitor controls.

1. Enable **PowerToys Settings > Power Display** and confirm DDC/CI discovery. Press **Win+Ctrl+Shift+P** and use the identify button to match monitor numbers.

2. Enable contrast, volume, rotation or input source per monitor. Controls depend on reported support. Changing to an input without a signal may require the monitor’s physical controls to switch back.

3. With two supported displays enable **Link brightness levels**. Expand **Individual displays** and exclude any monitor that should keep an independent slider.

![Flyout — Win+Ctrl+Shift+P → Linked group — One slider → Tray wheel — Step 5](./assets/diagram.svg)

4. Enable the tray icon and set **Tray icon mouse wheel** to primary or all displays. **Mouse wheel increment** defaults to 5 and also controls slider steps.

5. Increase **Monitor refresh delay** if hot-plug detection is premature. **Max compatibility mode** probes more features and can interrupt the signal. Wait for wake-up rescans to finish before adjusting values.
