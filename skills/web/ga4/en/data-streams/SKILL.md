---
name: ga4-data-streams
title: "Web and app streams and the measurement ID"
description: "Match a Google tag to its web destination or register a mobile app with Firebase."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Collection", "Data streams", "Add stream", "Measurement ID"]
sources:
  - title: "Set up Analytics for a website and/or app"
    url: "https://support.google.com/analytics/answer/9304153?hl=en"
  - title: "Find your Google tag ID"
    url: "https://support.google.com/analytics/answer/9539598?hl=en"
---

# Web and app streams and the measurement ID

**Admin → Data collection and modification → Data streams → Add stream**

1. Select the property first. For an existing site open its **Web** row and copy **Measurement ID** from stream details. The numeric stream ID and property ID cannot replace `G-XXXXXXXXXX`.

2. For a new **Web** stream select the protocol, enter the website URL without repeating the protocol, name the stream and review **Enhanced measurement**.

3. Click **Create stream → View tag instructions**. Reuse the existing tag or install it once. Running both a CMS integration and a manual snippet can double page views.

![Web → G-XXXXXXXXXX → Google tag · iOS → Bundle ID → Firebase SDK · Android → Package name → Firebase SDK](./assets/data-streams.svg)

4. For **iOS app** enter the bundle ID. For **Android app** use the package name. Choose **Register app**, download the configuration file and follow the Firebase SDK steps.

5. Use separate app streams for each platform. In **Reports → Realtime overview**, compare by stream name to isolate the installation sending events.
