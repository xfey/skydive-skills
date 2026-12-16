---
name: rhino-command-aliases
title: "Command prompts, aliases and portable macros"
description: "Bind a short alias to a sequence of English commands and options."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Aliases", "Command macro", "Command line", "Zoom"]
sources:
  - title: "McNeel · Rhino 8 · Aliases options"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/options/aliases.htm"
  - title: "McNeel · Rhino 8 · Rhino scripting"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/information/rhinoscripting.htm"
  - title: "McNeel · Rhino 8 · The Rhino window"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/user_interface/rhino_window.htm"
  - title: "McNeel · Rhino 8 · Zoom"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zoom.htm"
  - title: "McNeel · Rhino 8 · Grasshopper"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/grasshopper.htm"
---

# Command prompts, aliases and portable macros

Each space in a macro normally sends Enter. Read the prompts in order before combining steps.

- Type a command in a viewport and choose an autocomplete match. Click a command option or type it, then press Enter to accept the current value. Esc cancels.

- Open **Aliases** in Rhino Settings on Mac (**Tools → Options → Aliases** on Windows). Pair a new alias such as `zpick` with a **Command macro**.

![Command prompts, aliases and portable macros · Alias / Command / Option](./assets/controls.svg)

- Use `! _Zoom _Selected` to cancel an active command and frame selected objects. Prefix **each** English command and option with `_` for other language installations.

- A leading hyphen requests command-line options where supported. Try `_-Grasshopper` to see the scriptable controls before adding arguments.
