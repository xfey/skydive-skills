---
name: figma-swap-libraries
title: "Swap library matching and style overrides"
description: "Match assets across published libraries, handle missing references and control overrides during replacement."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [swap library, overrides, asset matching, team libraries]
sources:
  - title: "Swap libraries"
    url: "https://help.figma.com/hc/en-us/articles/4404856784663-Swap-libraries"
  - title: "什么？！你还不会搭建Figma设计组件库？ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6044611.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Swap library matching and style overrides

**Swap library** affects the current file. It requires library support, file edit access and view access to both libraries.

- Figma matches assets by name. Compare the full names in both published libraries before changing the reference. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Assets** to check whether the replacement component is available in this file.

- Open **Assets → Libraries → This file**, select the old library, then **Swap library → Choose library**. Pick the replacement.

- For a missing source, use **This file → View missing libraries** to locate it. Review checked pairs. For **None found**, leave the asset unchecked to retain its old link, or align names in the library and republish before retrying.

![Two matching names and one asset still pointing at the original library](./assets/swap-libraries.svg)

- **Swap default styles in instances** applies replacements as overrides. Clear it if instances should follow the replacement component’s defaults.

- Click **Swap library** to apply the selected pairs. **Cmd+Z** (Windows **Ctrl+Z**) reverses the swap during the same session.
