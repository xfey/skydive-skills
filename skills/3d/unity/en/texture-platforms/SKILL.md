---
name: unity-texture-platforms
title: "Texture overrides, ASTC blocks, BC7 and Crunch"
description: "Compare GPU block budgets against download compression and select platform-specific sizes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Texture Importer", "Compression", "ASTC", "BC7", "Crunch"]
sources:
  - title: "Unity 6 · Texture formats in memory"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/texture-compression-formats.html"
  - title: "Unity 6 · Choose a GPU texture format by platform"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/texture-choose-format-by-platform.html"
---

# Texture overrides, ASTC blocks, BC7 and Crunch

**Project → Texture → Inspector → platform tab**

Compare GPU block budgets against download compression and select platform-specific sizes.

- Set a Default baseline. Select the target icon and enable **Override for** that platform to unlock local settings.

- Lower **Max Size** before changing format. Halving both dimensions quarters the top-level texel count at the same bits per pixel.

- **Format → Automatic** follows platform and alpha requirements. For supported desktops BC7 uses 128 bits per 4×4 block, or 8 bits per pixel.

![BC7 · 4×4 8 bpp · ASTC · 6×6 3.56 bpp · ASTC · 8×8 2 bpp](./assets/controls.svg)

- On supported mobile devices ASTC uses 128 bits per block. **6×6** averages 3.56 bits per pixel, **8×8** uses 2 with less detail.

- **Use Crunch Compression** works with eligible DXT or ETC formats. It shrinks stored data and decodes to the underlying GPU format on load.

- Increase compressor quality for fewer artifacts at longer import times. **Apply** and compare the platform preview. Unsupported formats can expand at runtime.
