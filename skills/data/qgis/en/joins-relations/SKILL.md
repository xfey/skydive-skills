---
name: qgis-joins-relations
title: "Attribute joins, calculated copies and one-to-many relations"
description: "Expose a single lookup value or show every related child record through a parent form."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Joins", "Field Calculator", "Relations", "Foreign key", "Join field"]
sources:
  - title: "QGIS 3.44 · Joins and relations"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/joins_relations.html"
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#using-the-field-calculator"
---

# Attribute joins, calculated copies and one-to-many relations

A join widens each target row. A project relation links records while both tables retain their own rows.

1. On the target open **Layer Properties → Joins → +**. Choose **Join layer**, its **Join field** and the local **Target field**. Match key types and use unique lookup keys. Duplicate keys expose only the first match.

2. Limit **Joined fields** and set **Custom field name prefix** to `j_`. Unmatched keys give NULL. To retain a snapshot use **Field Calculator** to copy `"j_value"` into a new stored field and save edits.

![Key cardinality](./assets/controls.svg)

3. For repeated child keys open **Project → Properties → Relations → Add Relation**. Set **Referenced (parent)** to the unique key and **Referencing (child)** to the foreign key.

4. Open the parent form to browse child rows. With a custom drag-and-drop form place the relation widget explicitly. The child’s **Relation Reference** widget can choose the parent.
