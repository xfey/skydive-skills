---
name: numbers-let-lambda
title: "LET variables and LAMBDA calculations with MAP"
description: "Name intermediate values, test a local function and apply it across a range in Numbers 14.4 or later."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["LET", "LAMBDA", "LAMBDA.APPLY", "MAP"]
sources:
  - title: "What’s new in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/whats-new-tan700f60676/mac"
  - title: "LET function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa911b361ce/web"
  - title: "LAMBDA function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa81643bf11/web"
  - title: "MAP function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa7bf25643c/web"
---

# LET variables and LAMBDA calculations with MAP

Name intermediate values, test a local function and apply it across a range in Numbers 14.4 or later.

1. Type `=` and choose **LET** in the Functions Browser. Enter name and value pairs, then a final expression. In `=LET(base,3,base^2+base)` both uses of base refer to 3.

2. Names appear as tokens and become available in the rest of that expression. LET accepts 1 to 126 pairs. Use `=LET(total,SUM(A2:A4),IF(total=0,0,A2/total))` to reuse a sum.

3. Define a subformula with `LAMBDA(x,x^2)`. Its last argument is the calculation. A bare LAMBDA in a cell returns an error. Test with `=LAMBDA.APPLY(3,LAMBDA(x,x^2))` to get 9.

![Inputs → A2:A4 → 2 · 3 · 4 · LAMBDA → x → x² → 3 → 9 · MAP → B2# → 4 · 9 · 16](./assets/diagram.svg)

4. In B2 enter `=MAP(A2:A4,LAMBDA(x,x^2))`. Each input supplies x once. The results spill into B2:B4 and can be referenced together as `B2#`.

5. Numbers keeps each LAMBDA local to its defining cell and disallows nested LAMBDA definitions. Imported Excel formulas referencing a named LAMBDA receive local copies.
