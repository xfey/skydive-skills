---
name: powertoys-run-plugins
title: "Tune PowerToys Run plugin scope and ranking"
description: "Keep specialized searches behind prefixes and tune delays for mixed results."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerToys Run", "Direct activation", "Global results"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/run"
---

# Tune PowerToys Run plugin scope and ranking

Keep specialized searches behind prefixes and tune delays for mixed results.

1. Open **PowerToys Settings > PowerToys Run > Plugins**. Enable a plugin and expand its settings to see its **Direct activation command**.

2. With **Include in global result** on, typing after **Alt+Space** searches that provider alongside others. Clear it to keep the plugin available by prefix only.

3. Type `@ color` to restrict results to PowerToys or `!!` followed by part of a previously selected result to search history. **Esc** hides Run.

![Global — Alt + Space → Direct — @ color → History — !! + text](./assets/diagram.svg)

4. Avoid new prefixes that begin paths or expressions. Assigning `(` to a plugin captures calculations starting with parentheses.

5. **Input smoothing** delays immediate and background plugins separately. Increase **Selected item weight** to promote reused results faster or set zero to disable that boost.
