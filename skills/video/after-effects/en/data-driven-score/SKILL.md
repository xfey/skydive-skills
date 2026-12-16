---
name: after-effects-data-driven-score
title: "JSON footage and sourceData expressions"
description: "Read one numeric field, normalize a slider and drive Source Text and Scale from the same value."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["JSON", "sourceData", "counter", "data-driven animation"]
sources:
  - title: "Work with Data-driven animation"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/data-driven-animation/data-driven-animations.html"
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# JSON footage and sourceData expressions

The expression converts a 0–100 slider to progress from zero to one. A data change then alters the destination without changing the timing.

1. Import a UTF-8 JSON file with **Cmd+I** (Windows **Ctrl+I**). The expressions below use `data.json` with one numeric field, `{"amount":84}`. Include the file as a layer so **Collect Files** can package it.

2. On a null named `CTRL` apply `Effect > Expression Controls > Slider Control`. Rename the effect `Progress` and animate its slider from **0 to 100** over the desired interval.

![One target • 84 · 0% · 50% · 100%](./assets/diagram.svg)

3. **Option-click** (Windows **Alt-click**) the **Source Text** stopwatch. Use `const t=thisComp.layer("CTRL").effect("Progress")(1)/100; Math.round(footage("data.json").sourceData.amount*t).toString()` to display a rounded integer.

4. For a bounded percentage on a 2D layer, press **S** and use `const t=thisComp.layer("CTRL").effect("Progress")(1)/100; [clamp(footage("data.json").sourceData.amount,0,100)*t,100]`. The first component scales X. Y stays at **100%**.

5. After editing the JSON, choose **Reload Footage** on its Project item. At **50%** progress, an input of **84** returns text **42** and X scale **42%**. Change the filename and field name in both expressions together.
