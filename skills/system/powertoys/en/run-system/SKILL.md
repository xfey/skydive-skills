---
name: powertoys-run-system
title: "Target windows, system settings and shell commands in Run"
description: "Choose direct prefixes for live processes, registry keys, services and terminal profiles."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerToys Run", "Window Walker", "Registry", "Shell"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/run"
---

# Target windows, system settings and shell commands in Run

Choose direct prefixes for live processes, registry keys, services and terminal profiles.

1. Press **Alt+Space** and type `<` plus a title or process name. Select a **Window Walker** match and press **Enter** to switch to that window.

2. Use `: hkcu` for **Registry** keys under the current user. For Windows settings use `$ display` or an area filter like `$ device:`.

3. Use `!status:running` to list running services. **Tab** reaches the service actions. A service is distinct from an app window.

![Window — < + title → Registry — : hkcu → Shell — > Shell:startup](./assets/diagram.svg)

4. Type `> Shell:startup` to open the startup folder through **Shell**. Use `_ powershell` to select a named Windows Terminal profile.

5. For a web destination use `//` with a URI or `??` with search terms. If the prefix differs, expand the relevant plugin in **PowerToys Settings > PowerToys Run > Plugins**.
