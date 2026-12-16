---
name: ga4-consent-settings
title: "Consent mode signals by data stream"
description: "Trace missing analytics storage, advertising and personalization signals to their source."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Diagnostics & Admin", "Consent settings", "Consent Mode", "ad_storage"]
sources:
  - title: "Verify and update consent settings in Google Analytics"
    url: "https://support.google.com/analytics/answer/14275483?hl=en"
  - title: "Consent mode on websites and mobile apps"
    url: "https://support.google.com/analytics/answer/9976101?hl=en"
---

# Consent mode signals by data stream

**Admin → Data collection and modification → Consent settings → Select stream**

1. Open each flagged stream. Review EEA traffic context where shown. A property can receive different consent signals from web, Android and iOS.

2. In **Behavior analytics consent signals** check `analytics_storage`. Under **Advertising related consent signals** inspect `ad_storage`, `ad_user_data` and `ad_personalization` separately.

3. Storage controls cookie access. The other two ad signals address sending user data for advertising and using it for personalization. A denied state differs from a missing signal.

![Analytics → analytics_storage → Analytics cookies · Ads storage → ad_storage → Ad cookies · Ads permissions → ad_user_data → ad_personalization](./assets/consent-settings.svg)

4. Review default consent and Google service settings below. Configure the actual banner or consent platform to send defaults before measurement and update them on user choice.

5. Use Tag Assistant’s **Consent** view to inspect the initial state and update. For apps check the SDK integration. Stream notifications may take 48–72 hours to refresh.
