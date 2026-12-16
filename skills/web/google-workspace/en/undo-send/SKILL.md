---
name: gws-undo-send
title: "Undo Send cancellation window"
description: "Set the delay for outgoing Gmail messages and reopen a canceled message for editing."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Undo Send", "Cancellation period"]
sources:
  - title: "Send or unsend Gmail messages"
    url: "https://support.google.com/mail/answer/2819488?hl=en"
---

# Undo Send cancellation window

**Gmail → Settings → See all settings → General → Undo Send**

- Open **Send cancellation period**. The choices are 5, 10, 20 and 30 seconds. Select 30 for the longest correction window.

- Scroll to **Save Changes**. The selected delay applies to subsequent sends from Gmail.

- After **Send**, look for **Message sent** at the lower left. Choose **Undo** while the action is visible.

![Send → 0 s · Undo available → 5 / 10 / 20 / 30 s · Window closed → No recall](./assets/diagram.svg)

- **View message** opens the outgoing message. To interrupt delivery choose **Undo** directly before leaving the page.

- The compose window reopens. Correct recipients or attachments, then send again or close the draft to keep it.

- After the window expires, deleting the copy in **Sent** only removes your copy. A future scheduled message has its own **Scheduled → Cancel send** control.
