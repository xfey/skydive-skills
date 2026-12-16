---
name: after-effects-collect-project-handoff
title: "Collect Files and project dependencies"
description: "Choose which nested assets, expression sources and proxies to include in a project copy."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Collect Files", "dependencies", "proxies", "handoff"]
sources:
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "Work with Data-driven animation"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/data-driven-animation/data-driven-animations.html"
---

# Collect Files and project dependencies

Collect Files creates a new project copy. Further changes in the open original stay outside that copy.

1. Save the working project. Add JSON or CSV footage used only by expressions as layers in the relevant comps. For expression-only references to other comps, include those comps in the selection too.

2. Select the delivery compositions in **Project**. Choose `File > Dependencies > Collect Files`. Under **Collect Source Files** choose **For Selected Comps**.

![Collect dependencies · Selected comp · Nested sources · Delivery folder](./assets/diagram.svg)

3. Clear **Obey Proxy Settings** to take originals and proxies together. With it enabled, collection can pick just the currently used files.

4. Enable **Reduce Project** to trim unused items from the collected copy. Use **Generate Report Only** first for a dependency inventory, then turn it off and click **Collect** to a new folder.

5. Open the collected AEP and inspect its footage paths. Review fonts and effects in the report. Fonts and third-party plug-ins still need to be available on the receiving machine.
