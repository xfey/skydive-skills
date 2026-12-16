---
name: excel-let-lambda-tier-fee
title: "LET variables and reusable named LAMBDA functions"
description: "Bind intermediate results, test parameter order and register a callable formula with Define Name."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [LET, LAMBDA, Define Name, parameter binding]
sources:
  - title: "LET function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/let-function"
  - title: "LAMBDA function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/lambda-function"
  - title: "Excel LAMBDA function | Exceljet"
    url: "https://exceljet.net/functions/lambda-function"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# LET variables and reusable named LAMBDA functions

LET assigns a name within one formula. LAMBDA exposes parameters to callers. This example rounds the portion of an input above 1 up to the next whole number, then applies a multiplier and a constant.

1. In B2 test `=LET(extra,MAX(0,A2-1),8+ROUNDUP(extra,0)*3)`. The last argument returns the result. With A2 set to 2.2, `extra` is 1.2.

2. Parameterize it with `=LAMBDA(val,base,rate,LET(extra,MAX(0,val-1),base+ROUNDUP(extra,0)*rate))(A2,8,3)`. The final parentheses invoke the test.
3. Choose `Formulas > Define Name`. Name it **StepValue**, scope **Workbook**. In **Refers to** paste the formula through the closing LAMBDA parenthesis, omitting `(A2,8,3)`. On Mac, **Cmd+F3** opens **Define Name** directly.

![LET names an intermediate calculation](./assets/lambda.svg)

4. Set D1 to 8 and E1 to 3. Enter `=StepValue(A2,$D$1,$E$1)` in B2 and fill down.

5. Test 1 and 1.01 to catch a misplaced rounding step. A bare LAMBDA in a worksheet cell returns `#CALC!` until invoked.

![LAMBDA returns different values across a threshold](./assets/let-lambda-tier-fee.svg)
