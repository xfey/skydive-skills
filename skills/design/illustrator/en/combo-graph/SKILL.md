---
name: illustrator-combo-graph
title: "Graph tools: data layout and mixed series types"
description: "Graph Data defines categories and legends, and Group Selection lets one series use a different graph type."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Column Graph, Line Graph, Group Selection, data]
sources:
  - title: "Create graphs"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/visualize-data/create-graphs.html"
  - title: "Add graph labels and data sets"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/visualize-data/add-graph-labels-and-data-sets.html"
  - title: "Select parts of a graph"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/visualize-data/select-parts-of-a-graph.html"
  - title: "Combine different graph types"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/visualize-data/combine-different-graph-types.html"
  - title: "Add graph data"
    url: "https://helpx.adobe.com/illustrator/desktop/automate-visualize-data/visualize-data/add-graph-data.html"
---

# Graph tools: data layout and mixed series types

Column and line series can share a value axis. Keep the graph grouped to retain its data table.

1. **Create the table.** Drag with **Column Graph (J)**. In **Graph Data**, leave the upper-left cell empty. Put series names across the first row and category labels down the first column.
2. **Populate series.** Enter one row per category, one number per series. Enclose numeric labels in double quotes to keep them as text. Click **Apply**.

![Legend keys and series selection · Two series, three categories · Select series B via its legend key](./assets/setup.svg)

3. **Select one series.** Hold **Direct Selection (A)** and choose **Group Selection**. Click a legend swatch once to select the key and again to include all columns in that series.
4. **Change type.** Choose `Object > Graph > Type` and select **Line**. Keep a shared axis for comparable values. Stacked series must share an axis for their heights to add up.
5. **Refresh.** Select the whole graph with **V** and choose `Object > Graph > Data`. Edit a value and click **Apply**. Ungrouping converts the graph to ordinary artwork and removes data editing.

![Column and line on a shared axis · Series B as a line at 40 · Series A · third value 35 → 50](./assets/result.svg)
