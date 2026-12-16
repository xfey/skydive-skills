---
name: audacity-mix-render
title: "Mix and Render with float headroom"
description: "Print track settings into a mix, retain editable originals and manage peaks before integer export."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Mix and Render", "Mix and Render to New Track", "32-bit float"]
sources:
  - title: "Audacity Manual · Mixing Audio Tracks"
    url: "https://manual.audacityteam.org/man/mixing.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity Manual · Sample Format - Bit Depth"
    url: "https://manual.audacityteam.org/man/sample_format_bit_depth.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Mix and Render with float headroom

Two equal in-phase signals add about 6 dB. Two identical −4 dBFS peaks can therefore sum to about +2 dBFS.

1. Select the source tracks and balance gain, pan and envelopes. Even a partial time selection mixes **whole tracks**.

2. `Tracks > Mix > Mix and Render` replaces the selected originals. Stereo sources or panned mono tracks make a stereo result.

3. Use `Mix and Render to New Track` in the same submenu to keep the originals. **⌘⇧M** (**Ctrl+Shift+M**) requires `Full`.

![Two sources −4 dBFS each · Float sum ≈ +2 dBFS · Output trim −3 dB → ≈ −1 dBFS](./assets/diagram.svg)

4. `Mute` the sources when auditioning or exporting the new track. Leaving both paths audible sums the mix a second time.

5. 32-bit float can retain over-range samples. Reduce the mix below 0 dBFS before integer PCM export. Lowering gain cannot restore an input already clipped at capture.
