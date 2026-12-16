---
name: kicad-skew-tuning
title: "Differential pair skew compensation"
description: "Correct the shorter member without extending both sides of a pair."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Tune Skew", "Differential Pair", "Length Matching", "Phase"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Length tuning"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#length-tuning"
  - title: "KiCad 9.0 · PCB Editor · Setting target length and skew"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#setting_target_length_and_skew"
  - title: "KiCad 9.0 · PCB Editor · Length tuning pitfalls and tips"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#length_tuning_pitfalls_and_tips"
---

# Differential pair skew compensation

Choose **Route → Tune Skew of a Differential Pair** or press **9**. Hover over a recognized pair to read the length difference and target.

- **Mismatch** in length units is `abs(LP − LN)`. With 42.6 mm and 42.0 mm traces the shorter side needs 0.6 mm extra for zero skew.

- **Click** the shorter side near the mismatch and move along it. Leave room for the added bends without violating spacing to the mate.

![Unequal paths · Short side only · Equal lengths](./assets/controls.svg)

- **8** lengthens a coupled pair together. Use **9** for the residual difference and inspect each leg after a via transition or asymmetric escape.

- **Skew rules** compare items in their matched set. Scope a rule to the intended pair and check the tuning pattern target with **E**.
