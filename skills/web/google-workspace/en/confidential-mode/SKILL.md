---
name: gws-confidential-mode
title: "Confidential mode, passcodes and early revocation"
description: "Set expiration for a message and its attachments and choose how recipients authenticate."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Confidential mode", "SMS passcode"]
sources:
  - title: "Send & open confidential emails"
    url: "https://support.google.com/mail/answer/7674059?hl=en"
---

# Confidential mode, passcodes and early revocation

**Gmail → Compose → Toggle confidential mode (lock and clock)**

- Choose an expiration from the dropdown. The same access period covers the message body and all attachments.

- **No SMS passcode** lets Gmail recipients open directly. Other recipients receive an email passcode.

- For **SMS passcode**, enter the recipient’s mobile number when prompted. Availability depends on the phone number’s region.

![Gmail + no SMS → Open directly · Other mail + no SMS → Email code · SMS passcode → Recipient phone](./assets/diagram.svg)

- Click **Save**. Use **Edit** at the bottom of the draft to change the expiration or passcode option before sending.

- To end access early, open **Sent**, select the confidential message and click **Remove access**. This also blocks opening its attachments.

- Gmail disables forwarding, copying, printing and downloading in the recipient interface. Screenshots and photos are still possible.
