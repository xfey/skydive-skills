---
name: tableau-background-maps
title: "Background map styles, Mapbox and WMS"
description: "Switch basemaps and manage the service layers drawn behind analytical marks."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Map Layers", "Mapbox", "WMS"]
sources:
  - title: "Tableau · Customize How a Map Looks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_options.htm"
  - title: "Tableau · Use Mapbox Maps"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_mapsources_mapbox.htm"
  - title: "Tableau · Use WMS Servers"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_mapsources_wms.htm"
---

# Background map styles, Mapbox and WMS

Background services provide geographic context. Worksheet fields continue to control the data marks in front.

1. Choose **Map → Background Maps** to select a map. With a Tableau background open **Map → Map Layers** to change style, washout and visible place labels.

2. For a hosted style choose **Map → Background Maps → Add Mapbox Map**. Enter a style name and the integration URL supplied by Mapbox, then select the new background.

![Tableau · Mapbox · WMS](./assets/controls.svg)

3. For a raster service choose **Map → Background Maps → WMS Servers**. Add the service URL, select the server as background and enable its advertised layers under **Map Layers**.

4. WMS delivers rendered images. To select or aggregate individual features, connect to feature geometry separately and use it on **Marks**.
