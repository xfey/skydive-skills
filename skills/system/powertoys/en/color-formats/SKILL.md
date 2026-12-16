---
name: powertoys-color-formats
title: "Edit Color Picker formats and clipboard syntax"
description: "Choose the default representation and construct reusable channel templates."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Color Picker", "HEX", "RGB", "HSL", "CMYK", "OKLCH"]
sources:
  - title: "Color Picker · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/color-picker"
  - title: "ColorFormatHelper.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/common/ManagedCommon/ColorFormatHelper.cs"
---

# Edit Color Picker formats and clipboard syntax

Choose the default representation and construct reusable channel templates.

1. Open **PowerToys Settings > Color Picker > Default color format**. This setting controls the clipboard output after **Win+Shift+C**. The default is HEX.

2. Under **Color formats** enable RGB, HSL, CMYK or OKLCH for additional editor rows. Use **… > Move up / Move down** to reorder them.

3. Choose **Add custom color format**, name it and enter `#%ReX%GrX%BlX`. Uppercase `X` gives each channel two uppercase hex digits. Lowercase `x` gives lowercase digits.

![Red channel — %ReX → FF → Green channel — %GrX → 80 → Blue channel — %BlX → 00](./assets/diagram.svg)

4. For decimal channels use `rgb(%Re, %Gr, %Bl)`. OKLCH uses `%Lo`, `%Oc` and `%Oh` for lightness, chroma and hue.

5. Copy a specific row from the editor without changing the default. Color Picker lacks wide-gamut and HDR sampling support even when a perceptual output format is selected.
