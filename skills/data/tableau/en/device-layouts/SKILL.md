---
name: tableau-device-layouts
title: "Device Designer and layout inheritance"
description: "Prepare device-specific layouts and predict which one a browser frame displays."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Device Preview", "Default", "Desktop", "Tablet", "Phone"]
sources:
  - title: "Tableau · Create Dashboard Layouts for Different Devices"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_dsd_create.htm"
  - title: "Tableau · Size and Lay Out Your Dashboard"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dashboards_organize_floatingandtiled.htm"
---

# Device Designer and layout inheritance

The Default dashboard supplies the pool of objects available to every device layout.

1. Add sheets, controls, legends and actions to **Default** first. Choose **Dashboard → Device Preview**, then a device type, model and orientation.

2. Choose **Add Layout** for Desktop or Tablet. Rearrange or remove objects within that layout. Keep the originals on Default for reuse elsewhere.

![Desktop · Tablet · Phone](./assets/controls.svg)

3. For Phone, **Auto-Generate Layout** follows Default changes. **Edit Layout** makes the arrangement independent. Use **Fit Width** for a vertically scrolling design.

4. The shorter iframe dimension in CSS pixels selects Phone at 500 or less, Tablet at 501–800 and Desktop above 800. A narrow desktop embed may therefore use the phone layout.
