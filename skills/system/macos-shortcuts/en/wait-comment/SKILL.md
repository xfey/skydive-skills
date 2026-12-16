---
name: macos-shortcuts-wait-comment
title: "Wait, Wait to Return and nonblocking feedback"
description: "Choose a timed delay, a return to Shortcuts or a confirmation dialog."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Wait", "Wait to Return", "Comment", "Show Alert", "Show Notification"]
sources:
  - title: "Use the Show Alert action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-show-alert-action-apdb9661c761/7.0/mac/26"
  - title: "Use the Show Notification action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-show-notification-action-apd2175adcab/7.0/mac/26"
  - title: "Navigate the action list · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/navigate-the-action-list-apdc33e4f4da/7.0/mac/26"
---

# Wait, Wait to Return and nonblocking feedback

Choose a timed delay, a return to Shortcuts or a confirmation dialog.

1. Search for **Wait** and set its duration in seconds. Control-click the duration to supply a numeric variable. Elapsed time alone cannot confirm completion in another app.

2. After **Open App**, insert **Wait to Return** to pause until the user returns to Shortcuts. Switching back resumes the following action.

3. Use **Show Alert** for a message that waits for **Done**. Enable the cancel button to offer an exit from the run.

![Wait — 2 seconds · Wait to Return — Back to Shortcuts · Show Notification — Continue now](./assets/diagram.svg)

4. Use **Show Notification** when the next action should start immediately. Insert a variable into the message to display the current value.

5. Drag **Comment** above a pause and document the expected return action or unit. Its contents stay in the editor and present no runtime prompt.
