---
name: cloudflare-account-2fa
title: "Dashboard two-factor authentication and recovery"
description: "Enroll TOTP or WebAuthn and preserve a way back into the account."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["2FA", "WebAuthn", "TOTP", "Backup codes"]
sources:
  - title: "Cloudflare Docs · Two-factor authentication"
    url: "https://developers.cloudflare.com/fundamentals/user-profiles/2fa/"
  - title: "Cloudflare Docs · Passkeys"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/passkeys/"
---

# Dashboard two-factor authentication and recovery

**My Profile → Authentication → Two-Factor Authentication → Set up**

Enroll TOTP or WebAuthn and preserve a way back into the account.

- Open your personal profile and confirm your identity when prompted. For an existing enrollment choose **Manage**. Account membership roles do not register personal authenticators.

- For **Mobile App Authentication → Add**, scan the QR code in an authenticator app and enter the current TOTP. If verification fails check automatic clock synchronization.

- Under **Security Key Authentication → Add** use a WebAuthn security key or a built-in authenticator such as Touch ID or Windows Hello. Follow the system prompt and name the device.

![TOTP app → Current code → Second factor / WebAuthn → Device approval → Second factor](./assets/diagram.svg)

- Save the displayed backup codes offline, separate from the enrolled device. Each recovery code works once. Regenerating codes replaces the old set.

- Register a second security key and test sign-in in another browser session before retiring an old factor. Zero Trust Access passkeys are configured separately for protected apps.
