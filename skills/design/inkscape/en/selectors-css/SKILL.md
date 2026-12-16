---
name: inkscape-selectors-css
title: "CSS selectors and style precedence"
description: "Match elements with reusable rules and diagnose inline overrides."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Selectors and CSS", "Class selector", "ID selector", "Inline style"]
sources:
  - title: "Inkscape · Guide · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 source · selectorsdialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/selectorsdialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# CSS selectors and style precedence

Match elements with reusable rules and diagnose inline overrides.

1. Open **Object → Selectors and CSS** (**⇧⌘Q**, **Ctrl+Shift+Q**). Use the add control to enter a selector, then expand it to inspect matching objects.

2. Use **path** for a tag, **.accent** for a shared class or **#detail** for a unique ID. Check class and id attributes in **Edit → XML Editor**.

![CSS selectors and style precedence · Element · Class selector · ID selector](./assets/controls.svg)

3. Add a declaration such as fill with value **#008899** in the rule editor. For equally specific rules of the same importance, the later declaration wins.

4. A normal inline style overrides normal class rules. Remove only the conflicting inline property to let the shared rule control it. Other local declarations can remain.
