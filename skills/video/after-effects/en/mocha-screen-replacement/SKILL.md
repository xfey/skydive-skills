---
name: after-effects-mocha-screen-replacement
title: "Mocha AE planar tracking and Corner Pin export"
description: "Define the tracking spline and output surface independently and transfer four corner tracks to a layer."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Mocha AE, planar tracking, planar surface, Corner Pin, X-Spline]
sources:
  - title: "Tracking and stabilization motion workflows in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "Boris FX • Mocha 2025 User Guide"
    url: "https://borisfx.com/documentation/mocha/12.0.0/"
  - title: "School of Motion • Using Mocha for Tracking and Clean Up in After Effects"
    url: "https://schoolofmotion.com/blog/mocha-tracking-clean-up-after-effects"
---

# Mocha AE planar tracking and Corner Pin export

An X-Spline defines the pixels Mocha tracks. The four Planar Surface corners define the output coordinates. Those boundaries can differ.

1. On the footage choose `Effect > Boris FX Mocha > Mocha AE`. Click the **Mocha** logo in **Effect Controls**. Start on a frame with clearly visible planar texture.

2. Use **Create X-Spline Layer** to surround coplanar detail. **Control-click** (Windows **right-click**) to close. Exclude occlusions and changing content. Add **Shear** and **Perspective** to translation, scale and rotation only when the motion requires them.

3. Track forward and backward from the reference. Enable **Show Planar Surface** and drag the four blue corners to the intended output bounds. Use **Show Planar Grid** to check for drift. Save and close Mocha.

![Tracking region and four output corners on the same plane](./assets/surface.svg)

4. In **Tracking Data** click **Create Track Data** and choose the tracked spline layer. Set **Export Option > Corner Pin**. Assign a full-frame precomp under **Layer Export To** and click **Apply Export**.

5. Match the target’s dimensions, start time and duration to the source. Keep its outer transforms at defaults and adjust content inside. Use a masked foreground copy above it for occlusion.

![Corner Pin target between the foreground matte and source](./assets/export.svg)
