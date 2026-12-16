---
name: after-effects-mocha-screen-replacement
title: "Replace a moving screen with Mocha AE"
description: "Track the bezel, align the planar surface to the active display, and export a Corner Pin to a replacement precomp."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Mocha AE, planar tracking, screen replacement, Corner Pin, X-Spline]
sources:
  - title: "Tracking and stabilization motion workflows in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "Boris FX • Mocha 2025 User Guide"
    url: "https://borisfx.com/documentation/mocha/12.0.0/"
  - title: "School of Motion • Using Mocha for Tracking and Clean Up in After Effects"
    url: "https://schoolofmotion.com/blog/mocha-tracking-clean-up-after-effects"
---

# Replace a moving screen with Mocha AE

Use a shot that fills the composition at 100% scale. Place an **Insert** precomp above it with the same frame size, start time and duration. Fill the precomp edge to edge with the new screen image.

1. On the original shot choose `Effect > Boris FX Mocha > Mocha AE`. Click the **Mocha** logo in **Effect Controls**. Start where all four corners are clear.
2. Use **Create X-Spline Layer** to trace textured areas of the rigid bezel. Right-click to close. Keep changing screen content outside the spline. For an oblique move include **Shear** and **Perspective** with translation, scale and rotation.
3. Track forward, return to the starting frame and track backward. Enable **Show Planar Surface**. Drag the blue corners to the four inner display corners. Check **Show Planar Grid** for slipping, then save and close Mocha.

![A tracking spline on the bezel and four surface corners on the display](./assets/surface.svg)

4. Under **Tracking Data**, click **Create Track Data**. If prompted, pick the bezel layer. Set **Export Option** to **Corner Pin**, **Layer Export To** to **Insert**, then click **Apply Export**.
5. Keep Insert’s outer transforms at their defaults. Resize the artwork inside it. For a finger crossing the glass, put a masked copy of the finger above Insert so it occludes the replacement.

![Four surface tracks drive the insert between the finger and the plate](./assets/export.svg)
