---
name: fusion-pattern-mirror
title: "Pattern distribution, feature computation and mirror"
description: "Choose the repeated object and decide whether every instance recalculates its termination."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pattern On Path", "Mirror", "Compute Type", "Adjust"]
sources:
  - title: "Autodesk Fusion · Pattern reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-PATTERN.htm"
  - title: "Autodesk Fusion · Mirror reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-MIRROR-DIALOG.htm"
  - title: "Autodesk Fusion · Create a pattern on a path"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-EF6AC718-E891-42FE-A2B5-C289D320FEDF.htm"
---

# Pattern distribution, feature computation and mirror

Under **Solid → Create → Pattern**, choose **Faces**, **Bodies**, timeline **Features** or assembly **Components** as the object type.

- **Rectangular Pattern** distributes along axes. **Extent** spans first to last, **Spacing** sets the pitch. **Circular Pattern** uses an axis and a full, partial or symmetric angle.

- **Pattern On Path** offsets the first position by **Start Point**. **Identical** preserves orientation. **Path Direction** turns copies with the path.

![Features across a sloping face](./assets/controls.svg)

- For features, **Compute Type → Optimized** copies faces fastest. **Identical** replicates the original result. **Adjust** recalculates each termination, useful for cuts ending on a slope.

- **Create → Mirror** reflects selections across a plane or planar face. Feature mirrors use the same compute choices. For touching mirrored bodies choose **Join** to merge them.
