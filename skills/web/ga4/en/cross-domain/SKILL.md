---
name: ga4-cross-domain
title: "Cross-domain measurement and linker checks"
description: "Preserve the same visitor and session across tagged domains and trace lost linker parameters."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Configure tag settings", "Configure your domains", "_gl"]
sources:
  - title: "Set up cross-domain measurement"
    url: "https://support.google.com/analytics/answer/10071811?hl=en"
---

# Cross-domain measurement and linker checks

**Admin → Data collection and modification → Data streams → Web → Select stream → Configure tag settings → Configure your domains**

1. Use the same web stream and `G-` ID on all participating pages. Configure domains where you control tagging, including the originating domain.

2. Accept appropriate suggestions with **Add** or click **Add condition**. Select a match type and enter the domain. Separate conditions match with OR.

3. **Save**, then click a real link or submit a form from one domain to another. A pasted destination URL bypasses link decoration.

![Source domain → shop.example → G-1234567890 · Link decoration → ?_gl=… → Preserve on redirect · Destination → pay.example → G-1234567890](./assets/cross-domain.svg)

4. Look for `_gl` in the destination URL. If it disappears, inspect each redirect in the browser Network panel with the log preserved. Forward the query string through every hop.

5. Configured destinations stop generating enhanced outbound clicks. A referral exclusion alone cannot transfer a client ID to a second domain.
