---
name: gws-filters
title: "Filters, automatic archiving and forwarding"
description: "Turn tested search criteria into routing rules and control which existing conversations change."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Filters", "Forwarding", "Archive"]
sources:
  - title: "Create rules to filter your emails"
    url: "https://support.google.com/mail/answer/6579?hl=en"
  - title: "Automatically forward Gmail messages to another account"
    url: "https://support.google.com/mail/answer/10957?hl=en"
---

# Filters, automatic archiving and forwarding

**Gmail → Show search options → Create filter**

- Fill **From**, **To** or **Has the words**. Run **Search**, inspect matches, then reopen search options. For a selected message use **More → Filter messages like these**.

- Combine **Skip the Inbox (Archive it)** with **Apply the label**. Pick or create a label. Archived mail stays searchable under **All Mail**.

- **Never send it to Spam** bypasses normal spam routing for matches. Narrow the sender and subject before using this action.

![Apply label → Include old mail · Skip Inbox → Archive · Forward → New matches only](./assets/diagram.svg)

- For **Forward it to**, verify the destination under **Settings → See all settings → Forwarding and POP/IMAP → Add a forwarding address**. Keep global forwarding off for selective delivery.

- **Also apply filter to matching conversations** processes existing matches for actions such as labeling. Forwarding only covers new messages. Replies must match independently.

- Click **Create filter**. Under **See all settings → Filters and Blocked Addresses**, use **edit → Continue → Update filter** or export selected rules as XML.
