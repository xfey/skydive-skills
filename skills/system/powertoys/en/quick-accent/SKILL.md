---
name: powertoys-quick-accent
title: "Tune Quick Accent triggers and character sets"
description: "Control the delay before the accent picker opens and narrow its candidates."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Quick Accent", "Activation key", "Character sets"]
sources:
  - title: "Quick Accent · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/quick-accent"
---

# Tune Quick Accent triggers and character sets

Control the delay before the accent picker opens and narrow its candidates.

1. In **PowerToys Settings > Quick Accent > Activation key**, select Left/Right Arrow, Space or both. Hold the base letter first, then press the trigger.

2. Set **Input delay (ms)** for this mode. The default is 300 ms and the minimum is 100 ms. Cycle with arrows or **Space** and release to insert.

3. With **Press and hold the letter**, the base character appears immediately. Holding for 500 ms by default opens the picker. Set **Hold duration** from 100 to 3000 ms.

![Base letter — Hold A → Trigger — Space → Choose — à · á · â](./assets/diagram.svg)

4. Under **Characters**, select language and symbol sets. Search for a character to locate its sets and hover for its Unicode name.

5. Enable frequency sorting to surface repeated choices. Use **Excluded apps** with one process name per line or suppress activation in Game Mode.
