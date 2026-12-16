---
name: powertoys-zones-restore
title: "Restore FancyZones placement and exclude apps"
description: "Resolve competing placement rules and isolate windows that resist snapping."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Excluded apps", "Window behavior"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Restore FancyZones placement and exclude apps

Resolve competing placement rules and isolate windows that resist snapping.

1. In **PowerToys Settings > FancyZones**, enable **Move newly created windows to the last known zone**. Snap the app once to establish its location.

2. Enable placement on the current active monitor as a fallback. It applies when the last-zone rule is off or the app has no recorded zone.

3. Keep windows in their zones on resolution changes. For layout changes, enable matching the new size and position by zone number. Original-size restoration applies when unsnapping.

![Known app — Last zone → No history — Active monitor → Exclude — Notepad.exe](./assets/diagram.svg)

4. In **Exclude applications from snapping to zones**, enter one name per line. `Notepad` also matches Notepad++, while `Notepad.exe` narrows the match.

5. For missing targets check popup and child-window snapping separately. An elevated target requires PowerToys running as administrator.
