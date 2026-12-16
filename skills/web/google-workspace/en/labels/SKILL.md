---
name: gws-labels
title: "Nested labels, colors and archive behavior"
description: "Organize one message under multiple labels and distinguish removing a label from deleting mail."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Gmail", "Labels", "Nested labels", "Colors"]
sources:
  - title: "Create & manage labels in Gmail"
    url: "https://support.google.com/mail/answer/118708?hl=en"
---

# Nested labels, colors and archive behavior

**Gmail → Labels → Create new label (+)**

- Name the label. Check **Nest label under**, choose a parent, then click **Create**. Expand the parent in the sidebar to see its children.

- Use the label’s **More → Edit** to change its name or parent. Nesting organizes the list without automatically applying the parent to each message.

- Under **More → Label color → Add custom color**, choose text and background colors. Recipients cannot see your private labels.

![Message / Inbox / A / B · Apply A + B / ✓ / ✓ / ✓ · Archive / — / ✓ / ✓ · Remove A / — / — / ✓](./assets/diagram.svg)

- Select messages → **Labels**, check several names and **Apply**. Unlike moving between folders, a message can appear under every checked label and still be in Inbox.

- **Archive** removes the Inbox label. Removing a custom label leaves other labels intact. Deleting the message moves it to Trash across all labels.

- In conversation view, labeling a thread affects its current messages. Use a matching filter to label future replies automatically.
