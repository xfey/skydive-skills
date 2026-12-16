---
name: capture-one-ai-crop
title: "AI Crop reference framing and tethered alignment"
description: "AI Crop (16.4+) uses a subject or face as a positioning reference, so the crop can follow movement between frames."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["AI Crop", "Apply Reference", "Crop", "Next Capture Adjustments"]
sources:
  - title: "AI Crop (Pro, Studio)"
    url: "https://support.captureone.com/hc/en-us/articles/18155069152797-AI-Crop-Pro-Studio"
  - title: "The Crop Tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002582997-The-Crop-Tool"
  - title: "Adding adjustments to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002556677-Adding-adjustments-to-captured-images"
---

# AI Crop reference framing and tethered alignment

AI Crop (16.4+) uses a subject or face as a positioning reference, so the crop can follow movement between frames.

1. In **Shape > Crop**, press **C** and frame the primary variant at the desired ratio. Click **Set as reference** to record the composition.

2. Select the destination variants and click **Apply reference**. Capture One detects faces or subjects and adapts the crop position while matching the reference ratio.

![Reference (Set the framing) · New frame (Subject moves) · Apply reference (Crop follows subject)](./assets/controls.svg)

3. For tethering, leave the reference set and enable **Next Capture Adjustments > Apply AI Crop**. Clear the checkbox when subsequent shots should use independent framing.

4. In Studio, the dedicated **AI Crop** tool adds **Face** and **Subject** modes alongside Auto. Under Subject, fixing all four margins allows the aspect ratio to change. Constrain just one opposing pair to keep a fixed ratio.
