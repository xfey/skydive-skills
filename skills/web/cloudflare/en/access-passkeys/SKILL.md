---
name: cloudflare-access-passkeys
title: "Passkeys for Access login"
description: "Enable passkey sign-in for Access applications and enroll a device authenticator."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Passkeys", "WebAuthn", "Access"]
sources:
  - title: "Cloudflare Docs · Passkeys"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/passkeys/"
  - title: "Cloudflare Docs · Two-factor authentication"
    url: "https://developers.cloudflare.com/fundamentals/user-profiles/2fa/"
---

# Passkeys for Access login

**Zero Trust → Integrations → Identity providers → Add an identity provider → Passkeys**

Enable passkey sign-in for Access applications and enroll a device authenticator.

- Add **Passkeys** and save. **Automatically prompt on the login page** opens the browser’s passkey chooser for returning users.

- Open **Access controls → Applications → … → Edit → Login methods**. If **Accept all available identity providers** is off, add Passkeys to the allowed providers.

- Open the protected app and select **Sign in with a passkey → Don't have a passkey? Set one up**. Verify identity with an available login method.

![Enable provider → App login methods → Verify identity → Add passkey → Device prompt → Policy check](./assets/diagram.svg)

- Name the credential, choose **Add passkey** and complete the browser or operating system prompt. A subsequent sign-in must still satisfy application policies.

- Manage user credentials under **Team & Resources → Users**. Dashboard administrator second factors are managed separately under **My Profile → Authentication**.
