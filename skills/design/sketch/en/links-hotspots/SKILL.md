---
name: sketch-links-hotspots
title: "Links, Hotspots and back navigation"
description: "Choose a visible trigger or invisible hit area and distinguish history from frame order."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Links", "Hotspots", "Previous Frame", "Back", "Target Artboard"]
sources:
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
  - title: "Adding Hotspots"
    url: "https://www.sketch.com/docs/prototyping/adding-hotspots/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Links, Hotspots and back navigation

Use **Prototype → Interaction → Create Interaction** (I). Older references split Link (W) and Hotspot (H). In current Sketch the selection determines which you create.

- For a link, select a trigger layer or frame, press **I**, drag the connector and click the target frame (formerly Artboard). Targets may be on other pages.

- For a Hotspot clear the selection with **⌃Esc**, press **I** and draw a hit area. Or select a link and click **Prototype → Navigate → Create Hotspot layer**.

![Two paths reach one destination and Back returns to the actual origin](./assets/links-hotspots.svg)

- Choose **Inspector → Prototype → Target → Previous Frame** to go back to the actual origin. **None** disables the link. A nested Hotspot can have a different target per instance.

- **Prototype → Interaction → Link to Previous Frame** follows layout order. **Auto Link to Right Frame** tracks the neighbor when frames move. Check **Settings → Layers → Frame Export** for ordering.

- Drag the connector to retarget it. **Prototype → Remove Interaction** clears the selected link while **Remove All Interactions** also clears descendants.
