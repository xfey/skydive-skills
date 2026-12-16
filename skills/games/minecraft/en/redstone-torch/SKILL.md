---
name: minecraft-redstone-torch
title: "Torch inversion and burnout"
description: "Identify the attachment block and diagnose rapid toggling."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Redstone Torch", "Redstone circuits", "Redstone", "Inversion"]
sources:
  - title: "Minecraft Wiki · Redstone Torch"
    url: "https://minecraft.wiki/w/Redstone_Torch"
  - title: "Minecraft Wiki · Redstone circuits"
    url: "https://minecraft.wiki/w/Redstone_circuits"
---

# Torch inversion and burnout

Place a redstone torch on top of a conducting block or on its side. That **attachment block** is the input. A lit torch normally outputs strength 15.

- Power the attachment block with a lever or repeater to turn the torch off. Removing that power turns it back on after one redstone tick.

- The lit torch powers adjacent dust except through its attachment face. It strongly powers an eligible block directly above it.

![Input off · Torch on · 15 · Input on · Torch off · 0](./assets/redstone-torch.svg)

- To invert a signal, direct the input wire into the support and route a separate output away from the torch. A side wire touching the torch can receive power itself.

- Java burnout can occur when a torch switches off eight times in 60 game ticks. Smoke and a fizz sound accompany the temporary shutdown.

- Break the feedback path or add repeater delay. Allow the torch to cool and provide an update after the support loses power if it remains off.
