---
name: figma-cart-conditionals
title: "A cart stepper with variables and conditional checkout"
description: "Bind a number to two text layers, prevent negative quantities, and branch checkout on the live count."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [prototype variables, Set variable, Conditional, expressions, cart]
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

# A cart stepper with variables and conditional checkout

Use one number for the item row and cart badge. Prototype variables and conditionals require a supported plan such as Professional or Education.

1. Open `Variables > + Create variable > Number`. Name it **qty** and set its value to **0**. Select the quantity text and use `Text > Apply variable > qty`. Repeat on the badge. Both display the same number.
2. For a separate plus sign and background, select both and run `Frame selection` in Quick Actions **Cmd+K** (Windows **Ctrl+K**). Select the whole plus control and click `Prototype > Interactions > +`. Set `On click > Set variable`, **Target** to **qty**, **Value** to `qty + 1`. Pick the variable from suggestions when building the expression.

![A single number feeds the item quantity and cart badge](./assets/binding.svg)

3. On minus, use `On click > Conditional`. In **If** enter `qty > 0` and add `Set variable` with **Target qty** and **Value** `qty - 1` inside that branch. Leave **Else** empty. An action outside the branch runs even at zero.
4. Create two destination frames, **Review** and **Empty**. On the checkout button add `On click > Conditional`. For `qty > 0` choose `Navigate to > Review`. In **Else** choose `Navigate to > Empty`.
5. Select the cart and press **Option+Cmd+Return** (Windows **Ctrl+Alt+Enter**) to present. Click **−, +, +, −** from zero. Both displays should read **0, 1, 2, 1** in sequence.

![The minus and checkout buttons evaluate the same condition with different outcomes](./assets/branches.svg)
