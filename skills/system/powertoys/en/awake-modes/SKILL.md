---
name: powertoys-awake-modes
title: "Set Awake duration and display behavior"
description: "Choose a countdown, a fixed deadline or indefinite wakefulness without editing a power plan."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Awake", "Keep screen on", "Expiration"]
sources:
  - title: "Awake · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/awake"
---

# Set Awake duration and display behavior

Choose a countdown, a fixed deadline or indefinite wakefulness without editing a power plan.

1. Open **PowerToys Settings > Awake**, enable it and expand **Mode**. **Keep using the selected power plan** leaves Windows in control.

2. Choose **Keep awake indefinitely** to suppress idle sleep until disabled or closed. Explicit Sleep or Hibernate commands still work.

3. For **Keep awake for a time interval**, set hours and minutes. Editing either restarts the countdown from the last change.

![Indefinite — Until disabled → Interval — Hours + minutes → Expiration — Date + time](./assets/diagram.svg)

4. Use **Keep awake until expiration** for a fixed local date and time. At the deadline the usual power plan resumes.

5. Enable **Keep screen on** separately in a custom mode. Locking Windows allows the display to turn off while the computer stays awake. Unlocking restores display protection.
