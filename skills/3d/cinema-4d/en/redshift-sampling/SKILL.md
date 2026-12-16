---
name: cinema-4d-redshift-sampling
title: "Progressive IPR, bucket thresholds and denoising"
description: "Tune progressive feedback and final unified sampling against the same Render View region."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["OIDN", "OptiX", "Redshift", "Progressive", "Bucket", "Denoising"]
sources:
  - title: "Redshift · Sampling - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Sampling+-+Advanced.html"
  - title: "Redshift · Render View"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Render+View.html"
---

# Progressive IPR, bucket thresholds and denoising

Tune progressive feedback and final unified sampling against the same Render View region.

- In **Render Settings → Redshift → Advanced → Sampling** choose Interactive Rendering and Final Rendering modes independently. Progressive updates the entire frame over passes. Bucket completes regions using unified sampling.

- Enable **Automatic Sampling** and render a region containing the noise source. Try Threshold 0.01, then 0.005 at the same resolution. A lower threshold demands a smaller estimated error and typically more rays.

![Progressive (Passes) · Bucket (Threshold) · Denoising (OIDN · OptiX)](./assets/controls.svg)

- With automatic sampling off, Samples Min sets the floor and Max caps adaptive refinement. **Show Samples** reveals where the budget concentrates. Raising Max helps only where pixels reach it.

- Under **Denoising** choose OIDN across supported hardware or OptiX on compatible NVIDIA GPUs. Compare fine detail and consecutive frames with the raw result. Leave numeric utility passes undenoised.
