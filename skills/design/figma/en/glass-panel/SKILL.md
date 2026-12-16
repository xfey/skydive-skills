---
name: figma-glass-panel
title: "Background blur, Layer blur and Glass effects"
description: "Separate foreground and background blur, adjust frosted transparency and control edge refraction."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [glassmorphism, Background blur, glass, refraction]
sources:
  - title: "Apply effects to layers"
    url: "https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers"
  - title: "Illustrate a flower vase using shapes, transforms, and the glass effect"
    url: "https://help.figma.com/hc/en-us/articles/38456797147415-Illustrate-a-flower-vase-using-shapes-transforms-and-the-glass-effect"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Background blur, Layer blur and Glass effects

**Layer blur** softens the selected layer, including children of a group. **Background blur** samples content behind it.

- Under **Effects → +**, choose the blur type. Keep layer opacity at 100% and reduce **Fill** opacity to reveal the backdrop. An opaque fill hides background blur.

- **Uniform** applies one blur strength. **Progressive** controls the direction and start and end strengths. A flat background produces little visible change.

- For sharp foreground text, apply **Background blur** to the surface below it. Adjust fill opacity and blur radius separately. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select all with same effect** to adjust matching surfaces together.

![Soft background detail under sharp lettering and a refractive rim](./assets/glass-panel.svg)

- **Glass** and **Background blur** compete on one layer. Only the first enabled effect renders. Replace one with the other to compare.

- **Refraction** bends edges, **Depth** widens the curved rim, **Frost** blurs the center and **Dispersion** splits colors. Use **Light angle** for highlight direction. SVG export omits Glass.
