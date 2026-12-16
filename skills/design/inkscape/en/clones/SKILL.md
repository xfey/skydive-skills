---
name: inkscape-clones
title: "Linked clones and unlinking"
description: "Share source geometry while retaining independent instance transforms."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Create Clone", "Select Original", "Unlink Clone", "Inheritance"]
sources:
  - title: "Inkscape · Guide · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Linked clones and unlinking

Share source geometry while retaining independent instance transforms.

1. Use **Edit → Clone → Create Clone** (**⌥D**, **Alt+D**). Move the selected clone away from its original. Each instance can have its own scale and rotation.

2. Press **Shift+D** on a clone to select its original. Node edits there propagate to linked instances. A duplicate made with **⌘D** (**Ctrl+D**) of an ordinary path is independent.

![Linked clones and unlinking · Original · Clone · Unlink Clone](./assets/controls.svg)

3. For independent paint, unset the source fill or stroke so the clone can supply it through inheritance. Explicit paint on the original takes precedence.

4. Choose **Unlink Clone** (**⇧⌥D**, **Shift+Alt+D**) to turn an instance into editable geometry. Use recursive unlinking for nested clone references.
