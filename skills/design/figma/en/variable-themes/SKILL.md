---
name: figma-variable-themes
title: "Light and dark themes with variable aliases"
description: "Map semantic design tokens to palette colors and switch a frame between Light and Dark while its children inherit the mode."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [variables, design tokens, aliases, dark mode, color system]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
---

# Light and dark themes with variable aliases

Keep raw colors in one collection and theme decisions in another. Multiple modes require a plan that supports them, such as Professional or Education.

1. Open `Variables` in the left navigation. Choose `+ Create variable > Color`. Use `More options > Rename collection` to name the first collection **Palette**. Add **paper #FFFFFF**, **ink #101828**, **blue #175CD3** and **sky #84CAFF**.
2. Choose `More options > Create collection` and name it **Theme**. Create color variables **surface**, **text** and **link**. Rename the first value column **Light**. Click `New variable mode` beside the headers and name it **Dark**.
3. Right-click each Theme value, choose `Create alias` and pick its Palette variable under `Libraries`. For **surface / text / link** use **paper / ink / blue** in Light and **ink / paper / sky** in Dark. Changing **ink** now updates both text in Light mode and surfaces in Dark mode.

![Light and Dark aliases for surface, text and link](./assets/aliases.svg)

4. Select the card, then use `Fill > Apply styles and variables` to bind **surface** from **Theme**. Repeat for the title and link with **text** and **link**. Choose the square variable swatches. For repeated cards, Quick Actions **Cmd+K** (Windows **Ctrl+K**) → `Select matching layers` lets you bind matching titles together.
5. Duplicate the card with **Cmd+D** (Windows **Ctrl+D**). Select the copy and choose `Appearance > Apply variable mode > Theme > Dark`. Keep the original on **Light**.
6. If a nested title stays dark, select it and set `Apply variable mode > Theme > Auto` to inherit the frame mode. A literal hex fill also needs a variable binding.

![One set of bindings shown on two cards with inherited modes](./assets/inheritance.svg)
