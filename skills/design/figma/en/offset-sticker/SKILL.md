---
name: figma-offset-sticker
title: "Simplify vector, Delete and heal, and Offset vector"
description: "Reduce point count locally or globally and expand or contract a contour by a constant distance."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Simplify vector, offset vector, delete and heal, join]
sources:
  - title: "Simplify a vector path"
    url: "https://help.figma.com/hc/en-us/articles/33792593975575-Simplify-a-vector-path"
  - title: "Offset a vector path"
    url: "https://help.figma.com/hc/en-us/articles/33792861450263-Offset-a-vector-path"
---

# Simplify vector, Delete and heal, and Offset vector

Simplification changes point count. Offset changes the contour’s position. Both operations rewrite geometry, so use **Cmd+D** (Windows **Ctrl+D**) to retain an original.

- **Simplify vector** processes the whole selection. Search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for the command and adjust the slider while watching sharp corners and narrow openings.

- **Delete and heal** works locally. Press **Enter**, select only redundant points with **Lasso** and press **Shift+Delete**. The remaining neighbors reconnect.

- Exit edit mode. Choose **Offset vector → Amount**. A positive value expands a closed contour, a negative value contracts it.

![Reducing points before applying a positive offset with round joins](./assets/offset-sticker.svg)

- **Join** sets round or square corners. Confirm with **Enter**. An outward offset of d can close opposing gaps narrower than **2d**.

- For a separate outline, offset a duplicate beneath the original. Use **Cmd+Z** (Windows **Ctrl+Z**) and reduce **Amount** if detail disappears.
