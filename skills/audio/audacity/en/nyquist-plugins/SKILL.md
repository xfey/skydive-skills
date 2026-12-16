---
name: audacity-nyquist-plugins
title: "Plugin Manager and Nyquist Prompt"
description: "Rescan effect modules, enable a Nyquist extension or run a one-off selection processor."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Plugin Manager", "Nyquist Prompt", "Nyquist Plugin Installer"]
sources:
  - title: "Audacity Manual · Plugin Manager - Add / Remove Effects, Generators and Analyzers"
    url: "https://manual.audacityteam.org/man/manage_effects_generators_and_analyzers.html"
  - title: "Audacity Manual · Nyquist Plugin Installer"
    url: "https://manual.audacityteam.org/man/nyquist_plug_in_installer.html"
  - title: "Audacity Manual · Nyquist Prompt"
    url: "https://manual.audacityteam.org/man/nyquist_prompt.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Plugin Manager and Nyquist Prompt

The manager controls which installed plug-ins appear in menus. The prompt evaluates a command directly against selected audio.

1. Open `Effect > Plugin Manager`. Use `Rescan` after adding a plug-in to a supported location. Filter `Show` by `Disabled` to find inactive entries.

2. Check the `Enabled` column and confirm. Clearing a check hides the command while leaving the installed file in place.

3. For a downloaded .ny file, use `Tools > Nyquist Plugin Installer` to copy it into the user plug-in directory. Restart and check the relevant effect, analyzer or tool menu.

![Selection 100% · Nyquist Prompt × 0.5 · Result −6.02 dB](./assets/diagram.svg)

4. For a single operation select audio and open `Tools > Nyquist Prompt`. Enter `(mult 0.5 *track*)` to halve amplitude, a change of about −6.02 dB.

5. `Apply` writes returned audio into the selection. `Debug` runs the command with diagnostic output. A returned text value displays a message instead of replacing samples.
