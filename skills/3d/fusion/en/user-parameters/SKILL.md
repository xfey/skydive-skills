---
name: fusion-user-parameters
title: "User parameters, unit expressions and favorites"
description: "Drive sketch dimensions and feature distances from a shared expression with consistent units."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Change Parameters", "User Parameters", "Expressions", "Favorites"]
sources:
  - title: "Autodesk Fusion · Create or edit parameters"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-CHANGE-PARAMETERS.htm"
  - title: "Autodesk Fusion · Parameters reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-76272551-3275-46C4-AE4D-10D58B408C20.htm"
  - title: "Autodesk Fusion · Expressions and parameters in dimensions"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-715E7B9F-453B-4660-BC8B-E0C7B0E2ED80.htm"
---

# User parameters, unit expressions and favorites

In **Design → Solid → Modify → Change Parameters**, **User Parameters** hold named inputs. Model parameters belong to individual operations.

- Click **Add User Parameter**. Set **Name** to `wall`, **Unit** to mm and **Expression** to `2 mm`. **Value** shows the evaluated result.

- In a sketch dimension enter `wall * 3`. In an extrusion distance enter `wall + 1 mm`. Changing `wall` to 3 mm updates the two distances to 9 and 4 mm.

![One input, two distances](./assets/controls.svg)

- Add compatible quantities. Divide a length by a length for a unitless ratio. A pattern count needs a unitless integer. Use the star to collect frequently edited inputs in **Favorites**.

- Clear **Automatic Compute** to batch related changes, then **OK**. Keep input dependencies one-way so a result never feeds its own expression.
