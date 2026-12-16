---
name: sketchup-geolocation
title: "Add Location, true north and terrain context"
description: "Register a model on a map and choose flat imagery or an elevated terrain mesh."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Add Location", "True North Offset", "Site Context", "Terrain Mesh"]
sources:
  - title: "SketchUp · Finding and Using Add Location"
    url: "https://help.sketchup.com/en/sketchup/add-location"
  - title: "SketchUp · Geolocating with Add Location"
    url: "https://help.sketchup.com/en/sketchup/add-location-sketchup-desktop-0"
  - title: "SketchUp · Site Context with Add Location"
    url: "https://help.sketchup.com/en/site-context-add-location"
  - title: "SketchUp · Geolocation in Model Info"
    url: "https://help.sketchup.com/en/geolocation-model-info"
---

# Add Location, true north and terrain context

**File → Add Location** opens **Geolocate Model**. Search by address or place name, then drag the pin to register the model with the map. Read latitude and longitude in the side panel.

- Adjust the true north arrow or **True North Offset** to match the physical site. The north angle relates geographic north to model orientation. Moving the drawing axes alone changes the drawing frame.

- Choose **Continue → Skip Import** to keep the location without loading site geometry. Revisit **Window → Model Info → Geo-location** to inspect stored coordinates.

![Green axis and true north · Flat map and elevated mesh](./assets/controls.svg)

- In **Add Site Context**, adjust the import boundary. Choose a flat site for a planar map or **Elevated Site** for terrain. If importing both, switch them through **Geolocation Content** tags.

- Map resolution controls imagery detail. **Terrain Mesh** density controls triangle count. Increase density only where the slope requires it. A sharper image does not add elevation samples.
