---
name: indesign-live-preflight
title: "Live Preflight rules, scope and embedded profiles"
description: "Build production-specific checks, locate errors by page and share the active rule set."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Preflight", "Define Profiles", "IDPP", "Effective Resolution"]
sources:
  - title: "Configure and use the preflight panel"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html"
  - title: "Create and manage preflight profiles"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/create-and-manage-preflight-profiles.html"
  - title: "View and resolve preflight errors"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/view-and-resolve-preflight-errors.html"
  - title: "Turn on or off live preflight"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/live-preflighting.html"
---

# Live Preflight rules, scope and embedded profiles

The status indicator reports violations of the active profile within the chosen scope. A green indicator covers only enabled checks.

1. **Enable.** Open `Window > Output > Preflight` and turn on monitoring. In **Preflight Options** select all, visible or visible and printable layers. Set page range and whether to include pasteboard or nonprinting objects.

2. **Define.** Choose Define Profiles and create a profile. Enable missing or modified links, missing fonts and overset text. Under Images and Objects set the minimum effective image resolution required for output. Enable color-space and bleed checks as appropriate.

![Minimum · 250 ppi · 100% scale · 300 effective ppi · Same source enlarged · 150% scale · 200 effective ppi](./assets/live-preflight.svg)

3. **Apply.** Save, then select the profile in the panel. Expand a category and error, click its page number and read the object details. A 300 ppi source placed at 150% gives 200 effective ppi.

4. **Share.** Embed one custom profile in the document or use Export Profile to share an `.idpp` file. Preflight Options controls whether an opened document uses its embedded profile or the working profile.
