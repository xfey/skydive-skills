---
name: gws-plus-addresses
title: "Plus addressing and recipient filters"
description: "Route variations of a Gmail address to labels without creating separate accounts."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Plus addressing", "Aliases"]
sources:
  - title: "Send emails from a different address or alias"
    url: "https://support.google.com/mail/answer/22370?hl=en"
  - title: "Create rules to filter your emails"
    url: "https://support.google.com/mail/answer/6579?hl=en"
---

# Plus addressing and recipient filters

**Gmail → Show search options → To**

- For `user@gmail.com`, give out `user+tag@gmail.com`. Everything after `+` up to `@` identifies the variation.

- Mail still reaches the base mailbox. The variation has no separate login, password or storage quota.

- Search `to:user+tag@gmail.com`. For mail sent through a list, compare `deliveredto:user+tag@gmail.com` with the displayed **To** address.

![user+tag@gmail.com → To · user@gmail.com → Mailbox · label:tag → Filtered view](./assets/diagram.svg)

- Enter the full tagged address in **To → Create filter → Apply the label**. Choose one label per variation to keep the streams separate.

- Add **Skip the Inbox** for a label-only queue. Search `label:tag is:unread` if the chosen label is named tag.

- Some forms reject or strip plus signs. The base address is visible, and a recipient filter does not change the **From** address on replies.
