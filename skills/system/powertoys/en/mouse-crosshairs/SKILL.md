---
name: powertoys-mouse-crosshairs
title: "Adjust pointer crosshairs and guided movement"
description: "Mark one or both axes and keep the target clear at the center."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "Mouse Pointer Crosshairs", "Gliding cursor"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
  - title: "MousePointerCrosshairsProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/MousePointerCrosshairsProperties.cs"
---

# Adjust pointer crosshairs and guided movement

Mark one or both axes and keep the target clear at the center.

1. Enable **PowerToys Settings > Mouse utilities > Mouse Pointer Crosshairs**. Press **Win+Alt+P** to toggle the overlay.

2. Choose horizontal, vertical or both under **Orientation**. Enable **Fix crosshairs length** and enter pixels for short guides.

3. Increase **Center radius** to leave space around the pointer. Defaults are 20 px radius, 5 px thickness and 75% opacity.

![Crosshairs — Win + Alt + P → Center gap — 20 px radius → Glide — Win + Alt + .](./assets/diagram.svg)

4. Adjust border size and color for contrast. Enable automatic hiding when the pointer disappears to avoid guides over full-screen content.

5. Use **Win+Alt+.** for **Gliding cursor**. Adjust travel speed and starting delay separately for guided positioning. **Esc** or a click cancels.
