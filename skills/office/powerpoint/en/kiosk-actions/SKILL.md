---
name: powerpoint-kiosk-actions
title: "Action buttons and self-running kiosk navigation"
description: "Route clicks to chosen slides and use timed advances for unattended playback."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Action Settings, Hyperlink to, Kiosk, Loop, Advance Slide]
sources:
  - title: "Create a self-running presentation | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/create-a-self-running-presentation"
  - title: "Add commands to your presentation with action buttons | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-commands-to-your-presentation-with-action-buttons"
  - title: "Set the timing and speed of a transition | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/set-the-timing-and-speed-of-a-transition"
---

# Action buttons and self-running kiosk navigation

Choose `Insert > Shapes > Action Buttons` and drag a button. For an existing shape select `Insert > Action`. **Mouse Click** and **Mouse Over** have separate settings.

1. Set **Hyperlink to > Slide** for a fixed destination. **Last Slide Viewed** retraces the visitor’s route. **Previous Slide** follows slide order.

2. Put recurring navigation shapes on a layout in `View > Slide Master`. A slide-level object above a button can intercept clicks.

![Mouse Click (1 → 3) · Last Slide Viewed (3 → 1) · After (00:05)](./assets/kiosk-actions.svg)

3. In `Slide Show > Set Up Slide Show` select **Browsed at a kiosk (full screen)**. The show loops until Esc and ordinary background clicks no longer advance it. Give each manual branch a way back.

4. For automatic movement, set `Transitions > Advance Slide > After` on each timed slide and enable **Using timings, if present**. A page without a timer or action can stall the loop.
