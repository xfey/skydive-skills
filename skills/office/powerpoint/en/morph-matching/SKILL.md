---
name: powerpoint-morph-matching
title: "Morph transitions and forced !! object matching"
description: "Pair objects across adjacent slides and control whether Morph follows objects, words or characters."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Morph, Selection Pane, Effect Options, "!!", transition]
sources:
  - title: "Morph transition: Tips and tricks | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/morph-transition-tips-and-tricks"
  - title: "Use keyboard shortcuts to create PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
---

# Morph transitions and forced !! object matching

Duplicate a selected slide with ⌘⇧D (Windows Ctrl+Shift+D). On the second slide change position, size, rotation or fill. Leaving a duplicate intact preserves automatic matching.

1. To pair separately drawn shapes, open `Home > Arrange > Selection Pane` (Windows Alt+F10). Double-click each name and enter the same value, such as `!!A`, on both slides.

2. Use two ASCII exclamation marks. Keep each name unique per slide and match like types, such as picture to picture. A prefixed name never pairs with an unprefixed one.

![Slide 1 (!!A) · Morph (1 → 1) · Slide 2 (!!A)](./assets/morph-matching.svg)

3. Apply `Transitions > Morph` to the **destination**. Set **Duration** and preview. Under **Effect Options**, use **Objects** for shapes or **Words** and **Characters** to rearrange text.

4. Charts crossfade. For custom outlines use similar vertex counts and drawing direction. Multiple holes can prevent geometric interpolation.
