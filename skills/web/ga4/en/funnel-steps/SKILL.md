---
name: ga4-funnel-steps
title: "Funnel entry rules and ordered steps"
description: "Distinguish open entry, consecutive events and time-limited progression."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Steps", "Edit"]
sources:
  - title: "Funnel exploration"
    url: "https://support.google.com/analytics/answer/9327974?hl=en"
---

# Funnel entry rules and ordered steps

**Explore → Funnel exploration → Tab settings → Steps → Edit**

1. Name step one and add an event or dimension condition. Use AND for simultaneous requirements and OR for alternatives inside the step.

2. Click **Add step** for each stage, up to ten. **Indirectly followed by** permits intervening events. **Directly followed by** requires the next recorded event to match.

3. Set **Within** on a transition to limit elapsed time from the preceding step. Review the preview and **Apply**.

![Step A → view_item → Closed entry · Step B → add_to_cart → Open entry too · Step C → purchase → Must follow B](./assets/funnel-steps.svg)

4. Keep **Make open funnel** off for a closed funnel. A visitor starting at B only contributes if they later enter at A and proceed in order.

5. Turn it on to admit users at later stages. After entry, skipping B still breaks the sequence A → B → C. An open funnel can show more users at B than A.
