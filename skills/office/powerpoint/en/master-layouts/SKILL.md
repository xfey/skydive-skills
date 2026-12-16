---
name: powerpoint-master-layouts
title: "Slide Master inheritance and custom placeholders"
description: "Separate shared graphics from editable fields and propagate a revised layout to existing slides."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Slide Master, Layout, Insert Placeholder, Reset]
sources:
  - title: "Customize a slide master | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/customize-a-slide-master"
  - title: "Add, edit, or remove a placeholder on a slide layout | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-edit-or-remove-a-placeholder-on-a-slide-layout"
  - title: "Use keyboard shortcuts to create PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
  - title: "PPT母版设置运用教程 - 优品PPT"
    url: "https://www.ypppt.com/article/2017/4398.html"
---

# Slide Master inheritance and custom placeholders

In `View > Slide Master` (Mac ⌘⌥1), the large thumbnail governs its indented layouts. Place fixed artwork on the master or on just one layout. Normal view cannot select that artwork.

1. Right-click a layout and choose **Duplicate Layout**, then **Rename Layout**. Use **Hide Background Graphics** on the copy to suppress inherited artwork.

2. On the layout, use `Slide Master > Insert Placeholder` and drag a frame. **Picture** crops inserted images to the frame. **Content** accepts several object types. Edit the prompt inside a text placeholder.

![Slide Master · Layout · Slide](./assets/master-layouts.svg)

3. Choose **Close Master View**. Select existing slides with ⌘-click (Windows Ctrl-click) and reapply `Home > Layout` to pick up new placeholders.

4. `Home > Reset` restores placeholder positions, sizes and formatting while keeping content. Independent text boxes stay put.
