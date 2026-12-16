---
name: libreoffice-calc-solver
title: "Solver objectives and constraints"
description: "Optimize several variables subject to bounds, integrality or binary choices."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Solver", "Constraints", "Optimization"]
sources:
  - title: "Solver"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/solver.html"
  - title: "Solver Options"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/solver_options.html"
---

# Solver objectives and constraints

Open `Tools > Solver`. Set the target cell to a formula that responds to the proposed variable cells.

1. Choose maximum, minimum or a specified value. Select the editable input range as the cells to change.

2. Add constraint rows with a cell reference, operator and limit. Use integer or binary operators for whole numbers or 0/1 decisions.

![Variables · Constraints · Objective](./assets/calc-solver.svg)

3. Under **Options**, select a linear engine for linear expressions or an available nonlinear engine for curved relationships. Available limits depend on the engine.

4. Solve and keep the proposed values or restore the previous inputs. Conflicting bounds can make the problem infeasible.
