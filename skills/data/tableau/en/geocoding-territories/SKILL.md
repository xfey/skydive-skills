---
name: tableau-geocoding-territories
title: "Geographic roles, ambiguous locations and territories"
description: "Resolve place names with geographic context and group recognized areas into reusable boundaries."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Geographic Role", "Edit Locations", "Territories"]
sources:
  - title: "Tableau · Assign Geographic Roles"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_geographicroles.htm"
  - title: "Tableau · Edit Unknown or Ambiguous Locations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_editlocation.htm"
  - title: "Tableau · Create Territories on a Map"
    url: "https://help.tableau.com/current/pro/desktop/en-us/maps_custom_territories.htm"
---

# Geographic roles, ambiguous locations and territories

A geographic role connects field values to Tableau’s geocoding database. A geographic group can dissolve internal borders.

1. Open the field icon in **Data → Geographic Role** and choose the actual level. Double-click the field to map it with generated longitude and latitude.

2. For duplicate place names add country and state fields to **Detail**. Open **Map → Edit Locations** and set the parent geography from a field or a fixed location.

![Geographic Role · Edit Locations · Territory](./assets/controls.svg)

3. Click the unknown indicator to inspect unmatched names. Select a recognized match or use **Enter Latitude and Longitude** for a known point.

4. For polygon territories choose **Create → Group** on a geographic dimension. Group adjacent members, place the group on **Detail** with **Map** marks and remove the finer dimension to merge boundaries.
