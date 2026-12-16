---
name: fl-studio-tempo-fit
title: "Detect tempo, Fit to tempo and Stretch"
description: "Choose which tempo changes and switch clip edges between trimming and stretching."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fit to tempo", "Detect tempo", "Stretch", "BPM"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Sampler Channel"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_sampler.htm"
---

# Detect tempo, Fit to tempo and Stretch

1. In the Playlist (**F5**), open the Audio Clip’s upper-left menu > `Detect tempo`. Select a plausible BPM range. Accept the offered project tempo only to make the session follow the sample.

2. For the opposite direction choose `Fit to tempo`. Enter the original sample BPM when known or choose a detection range. A half-time estimate doubles the inferred beat duration.

3. Double-click the clip > `Time stretching > Mode`. Choose Stretch to preserve pitch during tempo changes, Resample to couple pitch and speed.

![Original → Source duration · Trim → Same speed · Stretch → Fit to bars](./assets/diagram.svg)

4. Focus Audio Clips and press **⇧M** to enable Stretch. Drag the clip edge to a bar line to scale its content. Toggle it off to trim or reveal content at the current rate.

5. Time settings belong to the channel. Choose `Make unique` first for one independently stretched occurrence. Right-click TIME to set an exact beat length.
