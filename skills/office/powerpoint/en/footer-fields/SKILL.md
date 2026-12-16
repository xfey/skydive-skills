---
name: powerpoint-footer-fields
title: "Slide numbers and missing footer fields"
description: "Set the starting number and trace a missing date, number or footer through the master and layout."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Header and Footer, Slide Number, Date and Time, Slide Master]
sources:
  - title: "Insert or change the slide numbers, date, or footer for on-screen slides in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/insert-or-change-the-slide-numbers-date-or-footer-for-on-screen-slides-in-powerpoint"
  - title: "Why can't I select and change the text in the footer? | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/why-can-t-i-select-and-change-the-text-in-the-footer"
  - title: "Customize a slide master | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/training/customize-a-slide-master"
---

# Slide numbers and missing footer fields

Open `Insert > Header & Footer > Slide` or `Insert > Slide Number`. Check **Slide number** and **Footer**, then enter the footer text. **Update automatically** uses the system date. **Fixed** keeps the value typed.

1. **Apply** affects selected slides. **Apply to All** sets the deck. **Don’t show on title slide** suppresses fields on title layouts but still counts the slide.

2. To number the second slide 1, set **Number slides from** to 0 in `Design > Slide Size > Page Setup` (Windows **Custom Slide Size**).

![Master (<#>) · Title slide (Hidden · 0) · Next slide (Visible · 1)](./assets/footer-fields.svg)

3. If a layout lacks numbers, open `View > Slide Master`. Enable **Slide number** under **Master Layout** on the parent, then enable **Footers** on that layout.

4. Move or style the `<#>` field itself. A typed number in a text box repeats unchanged. Notes and handouts have a separate tab in the footer dialog.
