---
name: figma-locale-prototype
title: "String bindings and Set variable mode in prototypes"
description: "Use a language collection to switch multiple text bindings and resolve page-level overrides."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [localization, string variables, Set variable mode, prototype]
sources:
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Variable modes in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/15253268379799-Variable-modes-in-prototypes"
  - title: "11 uses for variables beyond light and dark mode"
    url: "https://www.alicepackarddesign.com/blog/uses-for-variables-beyond-light-and-dark-mode"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# String bindings and Set variable mode in prototypes

**Set variable mode** changes one collection on the current prototype page. Other collections keep their own modes.

- In **Variables**, create a collection with a **String** variable per text role. Use **New variable mode** to add a column for each supported language.

- Bind each text layer with **Text → Apply variable**. For longer strings use constrained width and **Auto height**, or use **Hug contents** for single-line Auto Layout labels. Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Select matching layers** for repeated labels that share one binding.

- On a trigger choose **Prototype → Interactions → + → On click → Set variable mode**. Select the collection first, then its target mode. Give the reverse action a different target mode.

![A page action switches all inherited string values in one collection](./assets/locale-prototype.svg)

- In **Present**, only layers inheriting the page mode follow the action. Inspect **Appearance → Apply variable mode** on the text and each parent. Reset local overrides to **Auto**.

- For an expression that must read a specific translation, select the variable in the interaction editor and choose its **Modes** entry explicitly.
