---
name: fusion-selection-depth
title: "Selection filters, depth and crossing windows"
description: "Reach obscured faces or their owning components and control which objects a window includes."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Selection Filters", "Select Through", "Depth"]
sources:
  - title: "Autodesk Fusion · Select objects"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SELECT-OBJECTS.htm"
  - title: "Autodesk Fusion · Select multiple objects with selection modes"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SELECTION-MODES.htm"
  - title: "Autodesk Fusion · Use selection filters"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SELECTION-FILTERS.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Selection filters, depth and crossing windows

Open **Select → Selection Filters** to allow specific types such as **Body Faces** or **Sketch Curves**.

- **Selection Priority** targets a class such as components. Return to **Selection Filters → Select All** when individual edges stop responding.

- Hold the left mouse button over a stack. Hover over **Depth** entries from front to back, or use **Parents** to step up from a face to its body or component.

![Selection boundaries](./assets/controls.svg)

- **1** selects **Window**, **2** selects **Freeform**. Drag left to right for full enclosure, right to left for crossing. **3** paints a selection along the pointer path.

- **Selection Filters → Select Through** includes occluded objects in Window and Freeform selections. Clear it for visible geometry only.
