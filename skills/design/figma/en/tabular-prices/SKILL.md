---
name: figma-tabular-prices
title: "OpenType tabular figures and reusable text styles"
description: "Set figure width and alignment, then save typography settings without tying them to a text box size."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [OpenType, tabular numbers, text styles, lining figures]
sources:
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Use OpenType features"
    url: "https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# OpenType tabular figures and reusable text styles

Proportional figures vary in width. Tabular figures share one advance width, so changing a digit preserves the positions of adjacent digits.

- Select text and open **Typography → Type settings → Details → Numbers**. The options depend on the font’s OpenType features. For a font-wide change, use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select all with same font** and review the selection first.

- Under **Style**, choose **Monospace uppercase/lining** for equal-width digits aligned at the baseline. Old-style figures vary in vertical alignment.

- Compare equal-length strings of 1s and 8s. For decimal columns use equal precision, a common right edge and right text alignment.

![Tabular digits keep the same width for ones and eights](./assets/tabular-prices.svg)

- In **Typography** open the styles picker, click **+**, name the style and click **Create style**.

- Apply the saved style from the same picker. Set text-box width and alignment separately on each layer.
