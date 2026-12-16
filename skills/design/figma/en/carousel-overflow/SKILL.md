---
name: figma-carousel-overflow
title: "Nested horizontal and vertical scroll overflow"
description: "Configure independent scroll axes, clipped viewports and programmatic scrolling to child layers."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [carousel, horizontal scroll, nested overflow, Scroll to]
sources:
  - title: "Prototype scroll and overflow behavior"
    url: "https://help.figma.com/hc/en-us/articles/360039818734-Prototype-scroll-and-overflow-behavior"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Preserve scroll position in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360051747774-Preserve-scroll-position-in-prototypes"
---

# Nested horizontal and vertical scroll overflow

Each scrolling area needs a frame smaller than its content along the enabled axis.

- Use **Frame selection** in Quick Actions **Cmd+K** (Windows **Ctrl+K**) to wrap the horizontal children. Constrain the inner frame width and keep the children wider in total. Avoid **Hug contents** on the scrolling axis.

- Enable **Clip content** on both viewports. In **Prototype** (**Shift+E**) set **Scroll behavior → Overflow** to **Horizontal** inside and **Vertical** outside.

- For a partial preview of the next item, use **viewport width − first item width − gap**. A zero or negative result hides the next item completely.

![Visible portion of the next item after subtracting the first item and gap](./assets/carousel-overflow.svg)

- Place navigation controls outside the inner viewport. Connect each with **On click → Scroll to** and select its destination child. Use **Animate** for eased scrolling.

- The last item stops when the content edge reaches the viewport edge. To align it to the start, reserve trailing space equal to **viewport width − last item width**.
