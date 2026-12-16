---
name: cloudflare-members
title: "Member invitations and permission policies"
description: "Grant roles at the appropriate scope and audit overlapping memberships."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Members", "Roles", "Permission policies"]
sources:
  - title: "Cloudflare Docs · Manage"
    url: "https://developers.cloudflare.com/fundamentals/manage-members/manage/"
  - title: "Cloudflare Docs · Roles"
    url: "https://developers.cloudflare.com/fundamentals/manage-members/roles/"
---

# Member invitations and permission policies

**Account → Manage account → Members → Invite members**

Grant roles at the appropriate scope and audit overlapping memberships.

- Under **Add email addresses**, enter one or more comma-separated addresses. Group recipients only if they should receive the same permission policies.

- Under **Add permission policies**, select the resource scope first. Choose specific domains for site administration, or account scope for account-wide products.

- Select roles available for that scope. Read their descriptions carefully. **Domain Administrator** can include account-wide resources. Use a read-only role for inspection.

![Member → Zone A · Read → View records / Same member → Zone B · Edit DNS → Modify records](./assets/diagram.svg)

- Use another policy when the same member needs different access on another domain. Grants accumulate, so a narrow policy cannot cancel an existing broad one.

- Select **Invite members** and review invitation status. To revise an existing member use **… → View & Edit permission policies**. Check group grants before removing a direct policy.
