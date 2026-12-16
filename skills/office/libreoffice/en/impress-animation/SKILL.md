---
name: libreoffice-impress-animation
title: "Custom animation order and timing"
description: "Sequence entrance, emphasis and exit effects with click and delay controls."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Impress", "Custom Animation", "Effect Options", "Delay"]
sources:
  - title: "Animation Pane"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/06060000.html"
  - title: "Animating Objects in Presentation Slides"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/animated_objects.html"
---

# Custom animation order and timing

Select an object and open `View > Animation`. Click **+** to add a custom animation to the effect list.

1. Choose a category and effect. Add a second effect for another phase on the same object. Selecting an existing entry changes that effect.

2. Use the order buttons to arrange the list. **On click** waits for input. **With previous** shares the preceding start trigger.

![On click · With previous · After previous](./assets/impress-animation.svg)

3. **After previous** waits for the previous effect to finish. Delay offsets the chosen start and duration controls elapsed playback.

4. Open **Effect Options** for additional timing and text settings. Preview the entire sequence to see which items share a click.
