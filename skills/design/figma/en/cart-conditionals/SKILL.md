---
name: figma-cart-conditionals
title: "Prototype variables, Set variable and If/Else expressions"
description: "Bind a variable to multiple layers, calculate new values and route actions through Conditional branches."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [prototype variables, Set variable, Conditional, expressions, If Else]
sources:
  - title: "Use variables in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/14506587589399-Use-variables-in-prototypes"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Use expressions in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/15253194385943-Use-expressions-in-prototypes"
  - title: "Multiple actions and conditionals"
    url: "https://help.figma.com/hc/en-us/articles/15253220891799-Multiple-actions-and-conditionals"
---

# Prototype variables, Set variable and If/Else expressions

A binding reads a variable’s current value. A prototype action can change that value during playback on plans supporting advanced prototyping.

- **Variables → + Create variable → Number** creates a numeric target. Set its initial value. Use **Text → Apply variable** on each text layer that should display it.

- **Prototype → Interactions → +** adds a trigger to the selection. To make several layers one hotspot, first run **Frame selection** from Quick Actions **Cmd+K** (Windows **Ctrl+K**).

- **On click → Set variable** writes to **Target**. In **Value**, pick the variable from suggestions and enter an expression such as `n + 1`. Match the result type to the target.

![One numeric assignment updates both text bindings](./assets/binding.svg)

- **Conditional → If** evaluates a Boolean expression. For a zero lower bound, put **Set variable** with `n - 1` inside `n > 0`. An empty **Else** leaves the value unchanged.

- **If / Else** can each contain **Navigate to** with a different destination. Actions outside the condition are independent of its result. Use **Option+Cmd+Return** (Windows **Ctrl+Alt+Enter**) to test in **Present**.

![The same predicate can guard an assignment or select a destination](./assets/branches.svg)
