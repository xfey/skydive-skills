---
name: tableau-clusters
title: "K-means clusters and saved group membership"
description: "Choose clustering variables and cluster count, inspect centers and save assignments for reuse."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Cluster", "k-means", "Refit"]
sources:
  - title: "Tableau · Find Clusters in Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/clustering.htm"
  - title: "Tableau · Apply Advanced Analysis to the View (Analytics Pane)"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environ_workspace_analytics_pane.htm"
---

# K-means clusters and saved group membership

K-means assigns marks to nearby centers in variable space. The dimensions in the view determine the units being clustered.

1. Build a scatter plot with an identifier on **Detail**. Drag **Cluster** from **Analytics** into the view. Avoid a single mark representing the entire source.

2. In **Variables** add or remove fields and adjust each aggregation. Set 2–50 clusters or leave automatic selection to consider up to 25.

![Variables · k = 2 · k = 3](./assets/controls.svg)

3. Right-click **Clusters** on **Marks** and choose **Describe Clusters**. Compare center values, counts and within-group variation. Null measures can produce unclustered marks.

4. Drag the cluster field to **Data** to save a group. Use **Edit Group** to rename clusters and **Refit** to recompute saved assignments after the data changes.
