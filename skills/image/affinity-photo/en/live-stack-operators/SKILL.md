---
name: affinity-photo-live-stack-operators
title: "Live Stack Group alignment and operators"
description: "Reject transient objects, average noise or isolate change across an aligned sequence."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["New Stack", "Live Alignment", "Outlier", "Median", "Mean", "Range"]
sources:
  - title: "Affinity Photo 2 · Image stacks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Stacking/stacks.html"
  - title: "Affinity Photo 2 · Object removal using stacks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Stacking/stacks_objectremoval.html"
  - title: "Affinity Photo 2 · Noise reduction using stacks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Stacking/stacks_noisereduction.html"
---

# Live Stack Group alignment and operators

Reject transient objects, average noise or isolate change across an aligned sequence.

1. Choose **File > New Stack > Add**. Enable **Automatically Align Images**. **Scaling** adjusts position and size. **Perspective** also corrects viewpoint changes. **Live Alignment** keeps per-layer perspective filters editable.

2. In **Layers**, click the **Live Stack Group** mode icon. Default **Median** rejects transient values. For moving-object removal, each background location should be clear in a majority of frames.

![Live Stack Group alignment and operators · Median · Mean · Range](./assets/controls.svg)

3. **Mean** averages all samples to reduce independent noise, but moving content can leave trails. **Outlier** emphasizes inconsistent content for sequence composites.

4. **Maximum** retains the brightest values and **Minimum** the darkest. **Range** shows their difference. Inspect high-range outlines for misregistration and adjust the affected layer’s alignment handles.
