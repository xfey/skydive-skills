---
name: fusion-split-body-face
title: "Split Body and Split Face boundaries"
description: "Divide a solid into independent bodies or partition a face for local edits."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Split Body", "Split Face", "Splitting Tool"]
sources:
  - title: "Autodesk Fusion · Divide a face into multiple faces"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-BA98BF29-74B5-443D-AA06-02EE52CD7ED5.htm"
  - title: "Autodesk Fusion · Split a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SPLIT-BODY-SOLID.htm"
---

# Split Body and Split Face boundaries

Both commands live under **Design → Solid → Modify**. Choose according to what the next operation must select.

- In **Split Body** select **Body to Split**, then a plane, face or surface as **Splitting Tool**. The tool must cross the full section.

- Use **Extend Splitting Tool** when a finite surface stops short. The resulting bodies can move independently. Neither side is discarded.

![One tool, two topologies](./assets/controls.svg)

- In **Split Face** pick the receiving faces first. Use a splitting surface, project a curve **Along Vector** or map it by **Closest Point**.

- The new face boundary supports a local appearance or offset. The body count and volume remain unchanged until another operation modifies the region.
