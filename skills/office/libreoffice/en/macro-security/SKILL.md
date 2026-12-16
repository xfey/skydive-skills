---
name: libreoffice-macro-security
title: "Macro security and trusted locations"
description: "Distinguish signature trust, directory trust and document prompts."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Macro Security", "Trusted Sources", "Certificates"]
sources:
  - title: "Security"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/optionen/01030300.html"
  - title: "Security Level"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/optionen/macrosecurity_sl.html"
---

# Macro security and trusted locations

Open `LibreOffice > Preferences` (`Tools > Options` on Windows/Linux), then `LibreOffice > Security > Macro Security`.

1. **Very high** permits macros only from trusted file locations. A signature alone cannot override that limit.

2. **High** allows signed macros and trusted locations. **Medium** asks for confirmation for untrusted sources. **Low** allows macros without confirmation.

![Very high · High · Medium](./assets/macro-security.svg)

3. Review certificates and directories separately under **Trusted Sources**. Directory trust extends to other documents opened there.

4. Close and reopen the file to apply a new level. Changing the setting leaves the current document session unchanged.
