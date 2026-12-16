---
name: powertoys-cursor-wrap
title: "Gate CursorWrap by axis and modifier"
description: "Cross opposite desktop edges while preserving ordinary drags and single-screen behavior."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Mouse utilities", "CursorWrap", "Screen edges"]
sources:
  - title: "Mouse utilities · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/mouse-utilities"
  - title: "CursorWrapProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/CursorWrapProperties.cs"
---

# Gate CursorWrap by axis and modifier

Cross opposite desktop edges while preserving ordinary drags and single-screen behavior.

1. Enable **PowerToys Settings > Mouse utilities > CursorWrap**. **Win+Alt+U** toggles wrapping. Automatic activation on startup avoids toggling each session.

2. In **Wrap mode**, select horizontal only for left-to-right wrap or vertical only for top-to-bottom wrap. Both directions can operate together.

3. Set **Wrapping activation** to Always, Holding Ctrl or Holding Shift. For a gated crossing hold the key before reaching the edge.

![Toggle — Win + Alt + U → Gate — Hold Ctrl → Horizontal — Right → left](./assets/diagram.svg)

4. Select **Disable wrapping while dragging** to keep a file or window at the screen edge during a drag.

5. Use **Disable wrapping when using a single monitor** to suspend wrapping after disconnecting external displays without losing the configured axes.
