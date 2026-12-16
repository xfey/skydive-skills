---
name: ga4-google-ads
title: "Google Ads linking and auto-tagging"
description: "Connect the intended Ads customer and keep campaign identifiers through redirects."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advertising & Links", "Google Ads links", "Google Ads linking and auto-tagging"]
sources:
  - title: "Connect Google Ads to Google Analytics"
    url: "https://support.google.com/analytics/answer/9379420?hl=en"
  - title: "Create Google Ads conversions based on Google Analytics key events"
    url: "https://support.google.com/analytics/answer/10632359?hl=en"
---

# Google Ads linking and auto-tagging

**Admin → Product links → Google Ads links → Link**

1. Use an account with GA4 Editor or Administrator and Google Ads administrative access. Select **Choose Google Ads accounts** and match the customer ID.

2. A manager link can expose imported data to its client accounts. Select the intended scope and click **Confirm → Next**.

3. Review **Enable personalized advertising** separately from **Enable auto-tagging**. The first supports audience activation. The second attaches click identifiers such as `gclid`.

![Customer ID → Google Ads → Confirm account · Auto-tagging → gclid → Keep on redirect · GA4 → Acquisition → Session campaign](./assets/google-ads.svg)

4. Click **Next → Submit**. Ensure redirects preserve the query string. Allow up to 48 hours for Ads data in **Reports → Acquisition → Traffic acquisition**.

5. For bidding, create an Ads conversion from the intended Analytics key event. Check existing conversion actions before importing the same outcome again.
