---
name: libreoffice-draw-connectors
title: "Connector routing and endpoint attachment"
description: "Attach lines to movable shapes and adjust orthogonal routing."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Connectors", "Gluepoints", "Routing"]
sources:
  - title: "Creating a Flowchart"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/orgchart.html"
  - title: "Connectors"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/05170000.html"
  - title: "Using Gluepoints"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/guide/gluepoints.html"
---

# Connector routing and endpoint attachment

Choose `Shape > Insert > Connectors` in Draw. Select straight, angled or curved routing and the needed end markers.

1. Hover over the source to reveal its gluepoints. Drag from a point to the destination shape until the endpoint snaps.

2. Drop on a specific point to fix that attachment. Dropping on a highlighted shape allows the connector to choose a suitable side.

![Source · Connector · Target](./assets/draw-connectors.svg)

3. Drag the route handles to move intermediate segments. Use `Format > Connector` for line skew and endpoint spacing.

4. Move either shape to reroute the connection. A loose end that stays behind can be dragged back onto a gluepoint.
