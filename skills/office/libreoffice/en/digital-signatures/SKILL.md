---
name: libreoffice-digital-signatures
title: "Digital signatures for documents and PDFs"
description: "Sign a saved document, an exported PDF or an existing PDF file."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Digital Signatures", "Certificate", "Sign Existing PDF"]
sources:
  - title: "About Digital Signatures"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/digital_signatures.html"
  - title: "Signing Existing PDF"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/signexistingpdf.html"
  - title: "PDF Export Digital Signature"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_digital_signature.html"
---

# Digital signatures for documents and PDFs

Save the document and open `File > Digital Signatures > Digital Signatures`. Signing requires a certificate with an accessible private key.

1. Choose the signing action, select a certificate and confirm. The signature applies to the saved revision.

2. Inspect the signature list for validity and certificate trust. Editing and saving can invalidate or remove the earlier signature.

![Document · PDF export · Existing PDF](./assets/digital-signatures.svg)

3. To sign a new PDF, select a certificate on the digital signatures tab in **Export as PDF**. This signs the PDF output separately.

4. For a finished PDF use `File > Digital Signatures > Sign Existing PDF`. Draw opens the file read-only for signing.
