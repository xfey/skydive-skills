---
name: miro-erd-cardinality
title: "ERD entities, attribute rows and cardinality"
description: "Anchor relationships to a whole entity or directly to the attributes that participate in a join."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Entity", "Attribute rows", "One to many"]
sources:
  - title: "Miro for mapping & diagramming"
    url: "https://help.miro.com/hc/en-us/articles/4403634496402-Miro-for-mapping-diagramming"
  - title: "Connection lines"
    url: "https://help.miro.com/hc/en-us/articles/360017730733-Connection-lines"
---

# ERD entities, attribute rows and cardinality

Anchor relationships to a whole entity or directly to the attributes that participate in a join.

1. In `Shapes → All shapes → Manage shapes`, enable `ERD` on Business, Enterprise or Education. Drag an entity from the pack to the canvas.

2. Choose a one-, two- or three-column entity. Reserve additional columns for details such as key markers or data types alongside attribute names.

3. Use the entity’s `+` or the floating panel above or below it to insert attribute rows. Alternating row colors help track fields across columns.

![Entity · Attribute rows · One to many](./assets/diagram.svg)

4. Connect entity outlines for a conceptual relationship. To show the actual field pair, drag the connector from one attribute row to the other.

5. ERD connectors use cardinality symbols automatically. Inspect the start and end controls separately. A bar represents one, a crow’s foot many and a circle optional participation.
