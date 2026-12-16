---
name: qgis-attribute-forms
title: "Attribute form widgets, defaults and constraints"
description: "Control stored values, initial expressions and validation during feature entry."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Widget", "Value Relation", "Constraints", "Attributes Form", "Drag and Drop Designer"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#attributes-form-properties"
  - title: "QGIS 3.44 · Joins and relations"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/joins_relations.html"
---

# Attribute form widgets, defaults and constraints

A widget controls how an editor enters data. A constraint evaluates the value that would be saved.

1. Open **Layer Properties → Attributes Form**. Choose **Drag and Drop Designer**, add tabs or groups and drag fields into them. Select a field to configure its **Widget Type**.

2. **Value Map** displays fixed labels for stored codes. **Value Relation** reads keys and display values from another layer. **Range** supplies numeric bounds and step size.

![From a displayed choice to a stored value](./assets/controls.svg)

3. In **Default value** enter `now()` for a creation time. **Apply default value on update** recalculates it when the feature changes, suitable for a modification time.

4. Under **Constraints** combine **Not null** with an expression such as `"value" >= 0`. Enforced constraints block acceptance in the form. Soft checks flag a warning and allow entry.
