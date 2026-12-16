---
name: github-web-inbox-filters
title: "Inbox filters, Done and Saved"
description: "Separate unread updates from future subscriptions and save custom notification queries."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Notifications", "Inbox", "Done", "Save", "reason:"]
sources:
  - title: "GitHub Docs · Managing notifications from your inbox"
    url: "https://docs.github.com/en/subscriptions-and-notifications/how-tos/viewing-and-triaging-notifications/managing-notifications-from-your-inbox"
  - title: "GitHub Docs · Inbox filters"
    url: "https://docs.github.com/en/subscriptions-and-notifications/reference/inbox-filters"
  - title: "GitHub Docs · Keyboard shortcuts"
    url: "https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts"
---

# Inbox filters, Done and Saved

1. Press `g n` to open **Notifications**. Select **Unread** or enter `is:unread`. Use `reason:review-requested` for individual or team review requests.

2. Combine `repo:OWNER/REPO reason:mention` for direct mentions in one repository. `reason:team-mention` handles mentions of your team.

3. Click **Save** beside a query, name the filter and choose **Create**. Up to 15 custom filters are supported. Title text and negative qualifiers are unsupported.

![e · Done → Remove from inbox · Save → Keep indefinitely · Shift+M → Unsubscribe](./assets/inbox-filters.svg)

4. On a focused notification **Shift+I** marks read and **Shift+U** marks unread. Press `e` for **Done** to remove it from the inbox without unsubscribing.

5. `is:done` retrieves completed notifications for three months. A row’s **Save** bookmark keeps a notification indefinitely under **Saved** or `is:saved`.

6. Use **Shift+M** to unsubscribe from that thread. A later direct mention can subscribe you again.
