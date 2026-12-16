---
name: audacity-export-audio
title: "Export Audio, sample rate and metadata"
description: "Choose the export range, channel layout, format and tags independently of the editable project."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Export Audio", "Sample Rate", "Channels", "Metadata Editor"]
sources:
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity Manual · Metadata Tags Editor"
    url: "https://manual.audacityteam.org/man/metadata_editor.html"
  - title: "Audacity Manual · Advanced Mixing Options"
    url: "https://manual.audacityteam.org/man/advanced_mixing_options.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Export Audio, sample rate and metadata

Whole-project export follows mute and solo states. Hidden clip edges stay out of the file.

1. Open `File > Export Audio` **⌘⇧E** (**Ctrl+Shift+E**). Set `Folder` and `Format`. WAV PCM keeps uncompressed samples, FLAC compresses losslessly and MP3 uses lossy encoding.

2. Under `Export Range` choose `Entire Project` or `Current Selection`. The latter exports the chosen time span on all selected tracks, including muted ones.

3. Set `Sample Rate` for delivery, for example 48 kHz for video. Choose PCM bit depth or codec quality independently. Export conversion leaves source tracks at their own rates.

![Export Range Selection · Channels Two output channels · Format WAV · 48 kHz](./assets/diagram.svg)

4. `Channels` selects mono, stereo or `Custom mapping` where supported. For an explicit layout click `Configure` and connect tracks to output channels.

5. Use `Edit Metadata` for artist, title and other tags. Format support varies. Confirm the tags, then click `Export` to encode the file.
