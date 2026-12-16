---
name: acrobat-signature-validation
title: "Trusted timestamps and signature validation"
description: "Check signing time, certificate trust, document integrity and changes since signing separately."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Timestamp", "Validate signatures", "Signature Properties"]
sources:
  - title: "Add time stamps"
    url: "https://helpx.adobe.com/acrobat/desktop/e-sign-documents/fill-sign-documents/add-time-stamps.html"
  - title: "Validate digital signatures"
    url: "https://helpx.adobe.com/acrobat/desktop/e-sign-documents/manage-digital-signatures/validate-digital-sign.html"
  - title: "Compare signed document versions"
    url: "https://helpx.adobe.com/acrobat/desktop/e-sign-documents/manage-digital-signatures/compare-versions.html"
---

# Trusted timestamps and signature validation

Check signing time, certificate trust, document integrity and changes since signing separately.

1. In `Acrobat > Preferences` (Windows `Menu > Preferences`) open **Signatures > Document Timestamping > More > Time Stamp Servers**. Use **New** for the service URL or **Import** for settings, then **Set Default**.

2. Choose `All tools > Use a certificate > Timestamp` for a document timestamp and save. In **Signatures** distinguish server-backed time from a signer’s computer clock. An unverifiable timestamp cannot establish trusted time.

![Signed version → Integrity · Certificate → Trust chain · Time stamp → Server time](./assets/signature-validation.svg)

3. Use **Validate all signatures** or **Signatures > Options > Validate Signatures**. In **Signature Properties > Show Signer’s certificate** inspect the chain, validity period and revocation information. An unknown issuer alone does not prove modification.

4. Select the signature and **Options > Compare Signed Version to Current Version**. Compare later changes with certification permissions. A later permitted form fill can coexist with an intact earlier signed revision.
