---
name: github-web-watch-events
title: "Watch events and thread subscriptions"
description: "Follow releases without receiving every repository update and adjust individual threads."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Watch", "Custom", "Releases", "Unsubscribe"]
sources:
  - title: "GitHub Docs · Configuring notifications"
    url: "https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications"
  - title: "GitHub Docs · Managing your subscriptions"
    url: "https://docs.github.com/en/subscriptions-and-notifications/how-tos/managing-subscriptions-for-activity-on-github/managing-your-subscriptions"
  - title: "GitHub Docs · Triaging a single notification"
    url: "https://docs.github.com/en/subscriptions-and-notifications/how-tos/viewing-and-triaging-notifications/triaging-a-single-notification"
---

# Watch events and thread subscriptions

1. Open **Watch** or **Unwatch** at the top of a repository. **Participating and @mentions** covers threads you join, mentions and direct subscriptions.

2. To follow releases choose **Custom**, check only **Releases** and click **Apply**. Participation and mentions still generate notifications.

3. **All Activity** subscribes broadly, including issue and pull request conversations. **Ignore** also suppresses notifications for participation and mentions.

![Participating and @mentions → Personal activity · Custom · Releases → Also release events · All Activity → Repository-wide updates](./assets/watch-events.svg)

4. On an issue or PR select **Subscribe** or **Unsubscribe** in the sidebar to adjust that thread without changing the repository setting.

5. Use **Notifications → Customize → Custom** on that thread to choose specific updates, such as closure or merge.

6. Under personal **Settings → Notifications**, set delivery for **Watching** and **Participating**. Enable **On GitHub** for events that should reach the web inbox.
