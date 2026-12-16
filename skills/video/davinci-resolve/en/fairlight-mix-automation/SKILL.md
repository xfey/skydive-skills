---
name: davinci-resolve-fairlight-mix-automation
title: "Fairlight automation Write, Trim, Snap and Latch"
description: "Choose absolute or relative recording and control the fader response on release and transport stop."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Fairlight", "automation", "Snap", "Latch", "fader"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3905–3913"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3905"
---

# Fairlight automation Write, Trim, Snap and Latch

Mix automation stores mixer moves against timeline time. Write or Trim determines the values recorded. Touch and On Stop determine how recording ends.

1. On Fairlight (**Shift+7**), open `Automation Controls` beside the transport. Under `Enables` select only `Fader` for volume rides. Pan, Mute and EQ have separate enables.

2. `Write` replaces values with absolute positions. `Trim` offsets an existing pass while retaining its contours. Begin a relative fader move from unity.

3. Under `Touch` choose `Snap` to glide back to existing automation after release. `Latch` keeps writing the last value until stop. `Snap Latch` snaps faders and latches other controls.

![Snap returns to the existing level while Latch holds until stop](./assets/diagram.svg)

4. Set `On Stop > Return` to ramp back to existing data. Event extends to the next recorded event. Hold replaces subsequent data through the end of the track.

5. Press **Space** to play, move the fader and stop. Switch Touch off and disarm any individually armed strips to audition without writing another pass.
