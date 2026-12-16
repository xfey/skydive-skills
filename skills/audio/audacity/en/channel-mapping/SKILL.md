---
name: audacity-channel-mapping
title: "Custom channel mapping for multichannel export"
description: "Route project tracks to specific output slots, duplicate a feed or combine several tracks into one channel."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Custom mapping", "Channels", "Export Audio"]
sources:
  - title: "Audacity Manual · Advanced Mixing Options"
    url: "https://manual.audacityteam.org/man/advanced_mixing_options.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Custom channel mapping for multichannel export

Custom mapping defines numbered channels in one file. Multiple-file export creates separate files.

1. Open `File > Export Audio` **⌘⇧E** (**Ctrl+Shift+E**). Select a multichannel-capable format such as WAV and choose `Channels > Custom mapping`.

2. Click `Configure`. Source tracks appear on the left and numbered output channels on the right. Adjust the channel-count slider within the format limit.

3. Click a source and a destination to draw a link. Click their connecting line to remove it. A stereo source exposes its two component channels.

![Direct A → 1 · B → 2 · One to many A → 1 + 2 · Sum A + B → 1](./assets/diagram.svg)

4. Fan one source into multiple destinations to duplicate it. Route two sources to the same destination to sum them, allowing headroom for their combined peak.

5. Order links according to the recipient’s channel specification. Audacity assigns output numbers, while speaker roles depend on the playback system.
