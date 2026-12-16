---
name: qgis-network-analysis
title: "Shortest paths and service areas on line networks"
description: "Route by length or time and limit reachability using directional edges and travel costs."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Shortest path", "Fastest", "Service area", "Topology tolerance", "Direction field"]
sources:
  - title: "QGIS 3.44 · Network analysis"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/networkanalysis.html"
---

# Shortest paths and service areas on line networks

Network tools traverse connected line edges. A crossing without a shared node may be impassable.

1. Open **Processing → Toolbox → Shortest path (point to point)**. Choose the line network and pick the start and end on the canvas. Endpoints are located on the network.

2. Set **Maximum point distance from network** to reject distant endpoints. Leaving it empty allows a point to snap to the nearest edge even across a large gap.

![Network cost and reach](./assets/controls.svg)

3. **Shortest** minimizes distance. **Fastest** minimizes time using a speed field in km/h or the default speed. A longer edge can have lower cost.

4. In advanced parameters map **Direction field** values to forward, backward and both. Forward follows digitizing direction. **Topology tolerance** can connect nearly coincident nodes but can also join nearby parallel routes.

5. Use **Service area (from point)** to return reachable network segments. Enter distance in layer units for shortest or hours for fastest. A time cost of 0.25 represents 15 minutes.
