---
name: fusion-configuration-table
title: "Configuration rows, suppression and material themes"
description: "Vary selected dimensions, model features and display properties in one configured design."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Configuration Table", "Suppression", "Visibility", "Physical Material"]
sources:
  - title: "Autodesk Fusion · Create a Configured Design"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-CREATE-CONVERT-CD.htm"
  - title: "Autodesk Fusion · Configuration Table"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-CONFIGURATIONS.htm"
  - title: "Autodesk Fusion · Configurable aspects"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-CONFIGURABLE-ASPECTS.htm"
  - title: "Autodesk Fusion · Configure user parameters"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-USER-PARAMETERS.htm"
  - title: "Autodesk Fusion · Configure physical materials"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Configurations/files/CFG-PHYSICAL-MATERIAL.htm"
---

# Configuration rows, suppression and material themes

In **Design → Configure**, the **Configuration Table** has one row per variant and a column for each configured aspect.

- Use **Add Configurations** for rows. Choose **Add Parameters** and check **Configured** beside user parameters. Click a highlighted timeline feature to expose individual feature parameters.

- Choose **Suppression** on a feature to omit its geometry in selected rows. A suppressed parent also affects dependent operations.

![Two configurations of one body](./assets/controls.svg)

- Select a Browser object for **Visibility**. Hidden bodies still exist. Configure **Physical Material** for mass properties or **Appearance** for the visible finish.

- Assign a material theme to each row to reuse a set of assignments. Double-click the configuration name to activate the row and update the canvas.
