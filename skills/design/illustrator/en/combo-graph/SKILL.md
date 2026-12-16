---
name: illustrator-combo-graph
title: "Combine actuals and targets in a live graph"
description: "Use the legend to change one data series to a line and preserve the editable graph data."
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

# Combine actuals and targets in a live graph

Plot monthly sales as columns and a target in the same units as a line. Both series can use one value axis.

1. Drag with **Column Graph (J)**. In **Graph Data** leave the top-left cell empty. Enter **Actual** and **Target** across the first row and **Jan**, **Feb**, **Mar** down the first column.
2. Enter the three value pairs **30 / 40**, **45 / 40**, **35 / 40** and click **Apply**. Each month should show a pair of columns.

![Read the first row as a legend · Two series over three months · Select only the target series](./assets/setup.svg)

3. Hold **Direct Selection (A)** to find **Group Selection**. Click the Target legend swatch once, then again to select its entire series.
4. Choose `Object > Graph > Type` and select **Line**. Color that series orange. Use the same legend selection technique to fill the actual columns teal.
5. Leave the graph grouped. Select it with **V**, choose `Object > Graph > Data`, change March to **50** and click **Apply**. The final column now crosses the target.

![One value axis for both series · Target holds at 40 · March rises from 35 to 50](./assets/result.svg)
