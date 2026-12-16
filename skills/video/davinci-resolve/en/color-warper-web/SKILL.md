---
name: davinci-resolve-color-warper-web
title: "Color Warper hue–saturation web and point locks"
description: "Warp hue by angle and saturation by radius while pinning adjacent color samples."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Color Warper", "Hue-Saturation", "Chroma-Luma", "grid"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3142–3148"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3142"
---

# Color Warper hue–saturation web and point locks

**Hue-Saturation** uses a radial web. **Chroma-Luma** uses two rectangular grids for changing chroma relative to brightness.

1. On Color (**Shift+6**), open `Color Warper > Hue-Saturation`. Set grid resolution below the web. Fewer divisions spread a move over more colors. More divisions isolate narrower ranges.

2. Hover over the viewer to locate the sample crosshair and nearest grid point. **Option-click** (Windows **Alt-click**) a grid point to preview affected colors.

3. **Shift+Cmd-click** (Windows **Shift+Ctrl-click**) a color in the viewer to lock its nearest point. Unlocked neighbors can stretch with an adjustment.

![Angular hue and radial saturation moves with a locked sample](./assets/diagram.svg)

4. Drag around the center at constant radius for a hue shift. Drag outward for more saturation or inward to approach neutral. Avoid crossing neighboring grid lines.

5. The center protects neutrals until moved directly. Right-click a modified point to unlock it and restore its original position.
