---
name: obs-studio-safe-mode-logs
title: "Safe Mode and session logs"
description: "Isolate third-party extensions and compare the failing session with a clean restart."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["SAFE MODE", "Log Files", "View Current Log"]
sources:
  - title: "Launch Parameters"
    url: "https://obsproject.com/kb/launch-parameters"
  - title: "Plugins Guide"
    url: "https://obsproject.com/kb/plugins-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Safe Mode and session logs

Safe Mode changes what OBS loads at startup. A new profile changes output settings while loading the same extensions.

1. After an abnormal exit choose `Run in Safe Mode`. From an open session choose `Help > Restart in Safe Mode` where available. The title bar shows `SAFE MODE`.

2. Third-party plugins, scripts and WebSockets are disabled. Missing plugin sources and inactive remote controls are expected in this session.

3. Open `Help > Log Files > View Current Log` for the new startup log. Use `Show Log Files` to find the timestamped file for the previous run.

![Built-in sources remain available while three extension paths are disabled](./assets/diagram.svg)

4. Compare module loading and the first error around the same action. Successful startup alone cannot distinguish a script fault from a plugin fault.

5. Choose `Help > Restart in Normal Mode`. Restore or update suspect components one at a time and repeat the triggering action with the same profile and collection.
