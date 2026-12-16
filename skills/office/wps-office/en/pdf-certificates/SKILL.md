---
name: wps-office-pdf-certificates
title: "Certificate signatures, timestamps and verification"
description: "Place a signing field, select a digital identity and interpret verification results."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Field", "Certificate", "Verification"]
sources:
  - title: "Guide to Using Signature Field Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2081942050975731714-guide-to-using-signature-field-feature-in-wps-pdf"
  - title: "Guide to Using Certificate Signature Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534318727581697-guide-to-using-certificate-signature-feature-in-wps-pdf"
  - title: "Guide to Using Signature Verification Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534319499333634-guide-to-using-signature-verification-feature-in-wps-pdf"
  - title: "Guide to Using Timestamp Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2081942542124535810-guide-to-using-timestamp-feature-in-wps-pdf"
  - title: "PDF证书签名与普通签名盖章有什么不同？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/332358.html"
---

# Certificate signatures, timestamps and verification

On the Windows WPS PDF ribbon open `Protect > Signature Field`. Place the field and right-click **Edit** to change its bounds. On Mac this workflow requires a build with certificate tools.

1. A blank field only reserves a location. Click it or use **Certificate Signature**, choose an existing signing identity and complete the signing prompt.

2. **Protect > Timestamp** opens the timestamp server manager. Configure the service supplied for the signing workflow. A timestamp and certificate trust answer separate questions.

![Field · Certificate · Verification](./assets/pdf-certificates.svg)

3. Save the signed version and choose **Protect > Verify Signature**. Inspect both document changes and certificate trust. A self-signed identity may be unknown to another reader.

4. Content edits after signing can invalidate the signature. Apply page changes and compression before signing and preserve the version whose result was verified.
