---
name: cloudflare-audit-logs
title: "Audit log filters and resource history"
description: "Identify who changed an account resource and separate direct edits from automated follow-up actions."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Audit Logs", "Resource History", "Actor"]
sources:
  - title: "Cloudflare Docs · Audit Logs - version 2"
    url: "https://developers.cloudflare.com/fundamentals/account/account-security/audit-logs/"
  - title: "Cloudflare Docs · Review audit logs - v1"
    url: "https://developers.cloudflare.com/fundamentals/account/account-security/review-audit-logs/"
---

# Audit log filters and resource history

**Account → Manage account → Audit Logs**

Identify who changed an account resource and separate direct edits from automated follow-up actions.

- Select the account containing the resource. Set a narrow time range around the observed change. Audit Logs tracks configuration activity. Visitor blocks belong in Security Events.

- In **Audit Logs v2** inspect actor, action, resource and result. Compare dashboard and API activity. An automated system event may follow a member’s original action.

- Expand an entry and select **Filter** or **Exclude** beside the user, resource or action of interest. The analytics and table share time and filter selections.

![Member → Dashboard edit → User event / Automation → Related update → System event](./assets/diagram.svg)

- Select **History** for the resource. Pick an earlier entry to compare changed fields side by side, especially after a rename.

- The v2 dashboard queries the most recent 90 days of 18-month retention. For older entries use the audit API or an existing Logpush archive. Legacy views offer **Download CSV**.
