---
name: acrobat-digital-ids
title: "Create or register a signing digital ID"
description: "Distinguish a PKCS#12 identity with a private key from a public certificate."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Digital IDs", "PKCS#12", "PFX", "Signatures"]
sources:
  - title: "Create self-signed digital IDs"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/manage-digital-ids/create-self-signed-id.html"
  - title: "Register digital IDs"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/manage-digital-ids/register-ids.html"
  - title: "Add digital signatures"
    url: "https://helpx.adobe.com/acrobat/desktop/e-sign-documents/fill-sign-documents/add-digital-sign.html"
---

# Create or register a signing digital ID

Distinguish a PKCS#12 identity with a private key from a public certificate.

1. Open `Acrobat > Preferences` (Windows `Menu > Preferences`) > **Signatures > Identities & Trusted Certificates > More**. Select **Digital IDs** and the **Add Digital ID** icon.

2. For an existing identity choose **A file**, browse to the PKCS#12 file (`.p12` or `.pfx`), supply its password and finish. For a hardware token choose **A device connected to this computer**.

![PKCS#12 → .p12 / .pfx · Digital ID → Certificate + key · Public certificate → Verify signature](./assets/digital-ids.svg)

3. Choose **A new digital ID I want to create now** for a self-signed ID. Pick storage, enter identity information, choose the key algorithm and protect a file-based ID with a password. A self-signed identity requires separate trust verification.

4. In `All tools > Use a certificate > Digitally sign` select the registered ID. A public certificate alone can support verification but lacks the private key required to sign. Share only the public certificate with verifiers.
