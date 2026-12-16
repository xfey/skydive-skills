---
name: ga4-debugview
title: "DebugView timeline and parameter inspection"
description: "Isolate one debug device and inspect events, key events and current user properties."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "DebugView", "debug_mode"]
sources:
  - title: "Monitor events in DebugView"
    url: "https://support.google.com/analytics/answer/7201382?hl=en"
---

# DebugView timeline and parameter inspection

**Admin → Data display → DebugView**

1. Start Tag Assistant or Tag Manager **Preview** for your browser. Alternatively send `debug_mode=true` on a test tag or individual event. Apps require SDK debug mode.

2. Select **Debug device**. The central seconds stream covers 60 seconds. Click a circle in the left minutes stream to replay one of the last 30 minutes.

3. Use blue event, green key-event and orange user-property markers as cues. Click an event to expand parameters and compare names, values and timestamps.

![Blue → Event → page_view · Green → Key event → purchase · Orange → User property → member_tier](./assets/debugview.svg)

4. **Current User Properties** shows the latest device state. A parameter attached to one event can differ from this persistent state. Missing events may reflect consent or privacy controls.

5. End preview or remove the `debug_mode` field. Setting it to `false` does not disable debugging. For repeated tests review the Developer traffic filter under Admin.
