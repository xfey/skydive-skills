---
name: figma-library-handoff
title: "Publish a text style update and hand off in Dev Mode"
description: "Release a typography change, accept just that asset in a product file, and mark the updated screen ready for development."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [library, text styles, publish, Dev Mode, Ready for dev, handoff]
sources:
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Publish a library"
    url: "https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library"
  - title: "Add or remove a library from a design file"
    url: "https://help.figma.com/hc/en-us/articles/1500008731201-Add-or-remove-a-library-from-a-design-file"
  - title: "Review and accept library updates"
    url: "https://help.figma.com/hc/en-us/articles/360039234193-Review-and-accept-library-updates"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
  - title: "Guide to Dev Mode in Figma"
    url: "https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma"
  - title: "产品设计提效，10 分钟学会 Figma 组件库的搭建和使用 | 人人都是产品经理"
    url: "https://www.woshipm.com/ucd/5564773.html"
---

# Publish a text style update and hand off in Dev Mode

Use a team library file and a product file on a plan with library publishing. Dev Mode inspection requires a Full or Dev seat.

1. In the library file select **16 px** body text with **24 px** line height. Open the style picker in `Typography`, click **+**, name it `Body/Regular` and click `Create style`.
2. Open `Assets > Libraries > This file > Publish`. Select the text style, add a release note and click `Publish`. In the product file open `Assets > Libraries`, choose the library and click `Add to file`. Apply `Body/Regular` through the Typography style picker.
3. Back in the library file, hover over the style in the picker and click its edit icon. Set line height to **26 px**. Publish again with the note `Body/Regular 16/24 → 16/26`.

![Library release and product file adoption happen in separate files](./assets/release.svg)

4. In the product file click `Review library updates > Updates`. Click `Update` beside **Body/Regular**. This applies the style change across pages. A three-line auto-height paragraph gains **6 px**.
5. Select the updated screen frame. Open Quick Actions **Cmd+K** (Windows **Ctrl+K**) and choose `Mark as ready for dev`. Press **Shift+D** (Windows **Shift+D**) for Dev Mode. Select the paragraph and switch `Inspect` from `Code` to `List` to read the font size and line height.

![The updated paragraph grows six pixels and Inspect lists its new metrics](./assets/inspect.svg)
