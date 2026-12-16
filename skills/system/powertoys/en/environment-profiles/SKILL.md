---
name: powertoys-environment-profiles
title: "Apply and revert environment variable profiles"
description: "Switch related variables together and understand which value overrides a duplicate name."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Environment Variables", "Profile variables", "Applied variables"]
sources:
  - title: "Environment Variables · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/environment-variables"
---

# Apply and revert environment variable profiles

Switch related variables together and understand which value overrides a duplicate name.

1. Choose **PowerToys Settings > Environment Variables > Open Environment Variables > New profile**. Name the profile.

2. Use **Add variable** to create a name and value or bring in an existing User or System variable. Leave **Enabled** off to save without applying.

3. Switch the profile on. Only one can be active. **Applied variables** lists the effective Path first, followed by profile entries.

![Highest priority — Profile → Next — User → Fallback — System](./assets/diagram.svg)

4. For a duplicate ordinary name, profile takes precedence over User, then System. PowerToys saves the original user value when applying an override.

5. Turn off the profile to restore backed-up user values. Reopen a terminal or app to inherit the new environment if it still shows the previous values.
