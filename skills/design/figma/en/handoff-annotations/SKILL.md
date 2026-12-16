---
name: figma-handoff-annotations
title: "Measurements, annotations and Dev resource links"
description: "Save measurements, reference live layer properties and attach implementation links at component or instance scope."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [annotations, measurement, Dev resources, Ready for dev]
sources:
  - title: "Add measurements and annotate designs"
    url: "https://help.figma.com/hc/en-us/articles/20774752502935-Add-measurements-and-annotate-designs"
  - title: "Link Dev resources to layers in Dev Mode"
    url: "https://help.figma.com/hc/en-us/articles/15023231995927-Link-Dev-resources-to-layers-in-Dev-Mode"
  - title: "Dev Mode statuses and notifications"
    url: "https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications"
---

# Measurements, annotations and Dev resource links

On a paid plan use a Full seat and edit access. Saved measurements travel with the file. Holding **Option** (Windows **Alt**) gives a temporary reading.

- **Measurement** (**Shift+M**) — Hover over a layer and drag from an edge to another layer. Drag the measurement line away from the content. Double-click to customize its label.

- **Annotation** (**Shift+T**) — Click the target layer and write a note. Choose **+ Property** to include a value that updates with the design.

- Choose **Development**, **Interaction**, **Accessibility** or **Content** in the category menu. Right-click an annotation to filter by category.

![A saved measurement and a linked property accompany an interaction note](./assets/handoff-annotations.svg)

- Press **Shift+D** for Dev Mode. Select the layer and use **Inspect → Layer options → Add a dev resource link**. Paste the spec URL and press **Enter**.

- A resource on a main component is inherited by all instances. A link on an instance applies only there. To hand off a containing frame, run **Mark as ready for dev** in Quick Actions **Cmd+K** (Windows **Ctrl+K**).
