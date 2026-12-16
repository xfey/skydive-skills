---
name: acrobat-certificate-security
title: "Certificate encryption and reusable security policies"
description: "Assign permissions per recipient and choose when a policy asks for recipients or passwords."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Encrypt with Certificate", "Security policies", "Recipients"]
sources:
  - title: "Encrypt PDFs with certificates"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/encrypt-with-certificates/certificate-encrypt.html"
  - title: "Create certificate security policies"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/security-policies/create-certificate-policy.html"
  - title: "Protect PDFs with password security policies"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/security-policies/create-password-policy.html"
---

# Certificate encryption and reusable security policies

Assign permissions per recipient and choose when a policy asks for recipients or passwords.

1. Choose `All tools > Protect a PDF > Encrypt with Certificate`. In **Certificate Security Settings** choose the components and **Encryption Algorithm**. Adobe lists Acrobat 7+ for 128-bit AES and 9+ for 256-bit AES in this dialog.

2. Choose **Search** for directory identities or **Browse** for certificates. Include your own certificate to retain access. Each recipient needs the matching private key. Select recipients, set **Permissions**, then **Finish** and save.

![Public certificate → Encrypt for A · Private key → A can open · Policy → Fixed list / prompt](./assets/certificate-security.svg)

3. For repeated use open **Manage security policies > New > Use public key certificates**. Choose whether to ask for recipients each time or keep a fixed list. Review the summary before **Finish**.

4. A **Use passwords** policy can store passwords with the policy or request them at use. Creating a policy only saves settings. Select it, choose **Apply to Document**, then save the PDF.
