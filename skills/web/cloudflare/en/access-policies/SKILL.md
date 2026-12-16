---
name: cloudflare-access-policies
title: "Access policy logic and precedence"
description: "Combine Include, Require and Exclude rules and predict the first applicable action."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Access policies", "IdP", "Rule groups"]
sources:
  - title: "Cloudflare Docs · Policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/"
  - title: "Cloudflare Docs · Manage Access policies"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/policy-management/"
  - title: "Cloudflare Docs · Rule groups"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/policies/groups/"
---

# Access policy logic and precedence

**Zero Trust → Access controls → Policies → Add a policy**

Combine Include, Require and Exclude rules and predict the first applicable action.

- Name the policy and select **Allow**, **Block**, **Service Auth** or **Bypass**. Attach the saved policy to the intended application. Edits to reusable policies affect all linked apps.

- **Include** requires at least one matching option. Multiple email addresses are alternatives. **Require** adds mandatory conditions such as a particular identity provider or device posture.

- Any matching **Exclude** removes the requester from this policy. Another policy can still grant access. Under **Policies → Rule groups** group alternatives before requiring the group.

![Include · any → Require · all → No exclusion / Excluded → Policy skipped → Next policy](./assets/diagram.svg)

- Access evaluates Bypass and Service Auth first in displayed order, then Block and Allow in order. A matching decision ends evaluation. Put specific denies before broad grants within that group.

- **Bypass** removes Access enforcement and Access logging for matching requests. Use **Service Auth** for authenticated automation. Run **Policy tester → Test policies** with representative identities.
