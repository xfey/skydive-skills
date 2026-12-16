---
name: powertoys-command-not-found
title: "Manage Command Not Found suggestions"
description: "Connect PowerShell 7 feedback to WinGet through PowerToys Settings."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Command Not Found", "PowerShell 7", "WinGet"]
sources:
  - title: "Command Not Found · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/cmd-not-found"
---

# Manage Command Not Found suggestions

Connect PowerShell 7 feedback to WinGet through PowerToys Settings.

1. Open **PowerToys Settings > Command Not Found**. The integration uses PowerShell 7 and the **Microsoft.WinGet.Client** module.

2. Select **Install**. PowerToys enables the `PSFeedbackProvider` and `PSCommandNotFoundSuggestion` experimental features.

3. Installation appends a module-loading block to the PowerShell profile and creates the profile if missing.

![Settings — Install → New session — PowerShell 7 → Missing command — WinGet matches](./assets/diagram.svg)

4. Open a fresh PowerShell 7 session that loads the profile. An unrecognized command can now produce matching package suggestions without installing a package.

5. Use **Uninstall** on the same settings page to remove the added profile block. Reopen the shell to load the revised profile.
