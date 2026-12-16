---
name: libreoffice-macro-organizer
title: "Basic libraries and Python scripts"
description: "Locate document and profile macros and distinguish the two organizers."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice", "Organize Macros", "Basic", "Python"]
sources:
  - title: "Organize Macros"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/06130200.html"
  - title: "Basic Organizer"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/06130300.html"
  - title: "Scripting LibreOffice"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/scripting.html"
---

# Basic libraries and Python scripts

Open `Tools > Macros > Organize Macros` and select **Basic** or **Python**.

1. **My Macros** belongs to the user profile. A document container travels with that file in a macro-capable format such as ODF.

2. For Basic, expand a library and module to select a procedure. **Edit** opens the IDE. The organizer handles modules, dialogs and library import or export.

![Container · Basic · Python](./assets/macro-organizer.svg)

3. For Python, expand a script to select a callable function. The stock dialog runs scripts. Edit the `.py` source in an external editor.

4. To invoke an existing macro from a shortcut, select its entry under `Tools > Customize > Keyboard` and assign a free key combination.
