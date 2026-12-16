---
name: obs-studio-configuration-wizard
title: "Auto-Configuration Wizard and profile tests"
description: "Compare a bandwidth-tested streaming profile with a local recording configuration."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Auto-Configuration Wizard", "Profile", "Prefer hardware encoding"]
sources:
  - title: "Quick Start Guide"
    url: "https://obsproject.com/kb/quick-start-guide"
  - title: "Profiles"
    url: "https://obsproject.com/kb/profiles"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Auto-Configuration Wizard and profile tests

The wizard proposes a baseline for the active profile. The usage choice determines which constraints it tests.

1. Use `Profile > Duplicate...` to keep the existing output settings available. Run `Tools > Auto-Configuration Wizard` in the copy.

2. Choose `Optimize for streaming, recording is secondary` for a network target, `Optimize just for recording, I will not be streaming` for local encoding or `I will only be using the virtual camera` for a camera feed.

3. On `Video Settings` choose a canvas size. `Either 60 or 30, but prefer 60 when possible` favors motion when capacity is limited. `Either 60 or 30, but prefer high resolution` lets the wizard trade frame rate for detail.

![Streaming, recording and camera branches of the wizard](./assets/diagram.svg)

4. For streaming select the service and connect the account or supply a key. `Estimate bitrate with bandwidth test (may take a few minutes)` measures the route to the service. `Prefer hardware encoding` favors available hardware encoders.

5. Review `Final Results` for resolution, frame rate and encoder before `Apply Settings`. Switch profiles to restore the earlier output configuration.
