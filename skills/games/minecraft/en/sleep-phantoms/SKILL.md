---
name: minecraft-sleep-phantoms
title: "Sleep votes and phantom timer"
description: "Separate a successful rest from changing spawn or advancing the night."
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: en
os: [macos, windows, linux]
tags: ["Bed", "Phantom", "Statistics", "Time Since Last Rest"]
sources:
  - title: "Minecraft Wiki · Bed"
    url: "https://minecraft.wiki/w/Bed"
  - title: "Minecraft Wiki · Phantom"
    url: "https://minecraft.wiki/w/Phantom"
  - title: "Minecraft Wiki · Statistics"
    url: "https://minecraft.wiki/w/Statistics"
---

# Sleep votes and phantom timer

Use an Overworld bed at night or during a thunderstorm. Nearby monsters, an occupied bed or obstructed space can prevent entering it.

- Daytime use can set a respawn point without a rest. In Java, entering the bed to sleep resets the rest timer even if you leave before dawn.

- Check **Esc → Statistics → General → Time Since Last Rest**. Death also resets this counter.

![0 · Enter bed · 24,000 · One game day · 72,000 · Three days](./assets/sleep-phantoms.svg)

- After 72,000 active ticks without rest, phantom attempts can succeed. This is about one hour at normal speed, independent of the displayed day number.

- Java also checks conditions such as darkness, sky access and elevation near or above sea level. The chance grows with time awake.

- `/gamerule playersSleepingPercentage 50` requires half the eligible players, rounded up, to skip the night. `doInsomnia` controls phantom spawning separately.
