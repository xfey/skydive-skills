---
name: numbers-sliders-steppers
title: "Sliders, steppers and increments"
description: "Constrain interactive inputs to a range and expose each step at the right precision."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Slider", "Stepper", "Increment", "Minimum", "Maximum"]
sources:
  - title: "Add controls to cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# Sliders, steppers and increments

Constrain interactive inputs to a range and expose each step at the right precision.

1. Select cells and open `Format > Cell > Data Format`. Choose **Slider** for a draggable range or **Stepper** for one increment per click.

2. Set **Minimum** and **Maximum** to the two endpoints. **Increment** is the distance between stops, measured in stored units.

3. With endpoints 0 and 1 and increment 0.25 there are five positions including both ends. Choose a step that divides the span evenly to hit both endpoints.

![Minimum → 0.00 → Start · Increment → + 0.25 → 0.25 · 0.50 · Maximum → 1.00 → 5 positions](./assets/diagram.svg)

4. Use the **Format** pop-up below the control to choose a display and enough decimal places. For percentage display, 0.25 appears as 25%.

5. Reference the input cell in a formula or chart to see each change. Switch **Data Format** to **Number** to keep the last value as a static number.
