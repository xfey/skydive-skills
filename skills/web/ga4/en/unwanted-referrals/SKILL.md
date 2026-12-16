---
name: ga4-unwanted-referrals
title: "Unwanted referrals from payment gateways"
description: "Keep third-party return hops from replacing a campaign source."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Configure tag settings", "List unwanted referrals", "ignore_referrer"]
sources:
  - title: "Identify unwanted referrals"
    url: "https://support.google.com/analytics/answer/10327750?hl=en"
---

# Unwanted referrals from payment gateways

**Admin → Data collection and modification → Data streams → Web → Select stream → Configure tag settings → Show all → List unwanted referrals**

1. In **Reports → Acquisition → Traffic acquisition**, check **Session source / medium** for the payment host with `referral`. Confirm the actual returning hostname.

2. In the web stream choose the referral domain match type. Use exact matching for one host or a domain suffix match that covers its payment subdomains.

3. Use **Add condition** for each confirmed gateway, e.g. `paypal.com` or `stripe.com`. Conditions use OR. Save up to 50 unwanted referrals per stream.

![Acquisition → email → Original source · Payment host → paypal.com → Match referrer · Return page → ignore_referrer → Event retained](./assets/unwanted-referrals.svg)

4. On matched returns the tag sets `ignore_referrer=true`. Events remain available. The rule cannot restore missing campaign parameters or join visitors across sites.

5. Review fresh journeys. Historical rows persist and an earlier gateway referral can still get credit during the lookback window.
