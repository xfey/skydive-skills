---
name: cloudflare-email-routing
title: "Custom email addresses and catch-all routing"
description: "Forward matching recipients to verified inboxes and define the fallback for unmatched mail."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Email Routing", "MX", "Catch-all"]
sources:
  - title: "Cloudflare Docs · Route emails"
    url: "https://developers.cloudflare.com/email-service/get-started/route-emails/"
  - title: "Cloudflare Docs · Email routing rules"
    url: "https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/"
---

# Custom email addresses and catch-all routing

**Account → Compute → Email Service → Email Routing**

Forward matching recipients to verified inboxes and define the fallback for unmatched mail.

- Select **Onboard Domain**. Review the proposed MX records and SPF and DKIM TXT values before selecting **Done**. Replacing existing inbound MX changes where the whole domain receives mail. Older zones show **Email → Email Routing**.

- In **Destination Addresses**, add the receiving mailbox and follow **Verify email address** in the message. Forwarding alone provides no outbound SMTP mailbox.

- Select the domain → **Routing Rules → Create routing rule**. Enter the local part under **Email pattern**, choose **Send to an email** and the verified destination. Save.

![info@ → Active alias → Verified inbox / ifno@ → Catch-all → Drop](./assets/diagram.svg)

- Named active rules win. Edit **Catch-all** for unmatched or disabled aliases. Forward, send to a Worker or **Drop**. Disabling a named rule can expose it to catch-all forwarding.

- Test from a third mailbox. Some providers suppress a message sent from its own destination. Check the destination’s spam folder and the rule status.
