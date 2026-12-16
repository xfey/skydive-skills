---
name: illustrator-envelope-lettering
title: "Envelope Distort: top objects, contents and mesh editing"
description: "Envelope Distort separates the original artwork from its deformation so you can change text, contour and internal mesh independently."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Envelope Distort, Make with Top Object, warp, mesh]
sources:
  - title: "Distort objects with envelopes"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/distort-objects-with-envelopes.html"
  - title: "Edit the contents of envelopes"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/edit-the-contents-of-envelopes.html"
---

# Envelope Distort: top objects, contents and mesh editing

An envelope maps artwork to a boundary. A preset warp controls the whole shape, while a mesh adds local control.

1. **Use a contour.** Place a closed path above the content. Select both and choose `Object > Envelope Distort > Make with Top Object` (**Option+Cmd+C**, Windows **Alt+Ctrl+C**). The path becomes the envelope.
2. **Choose another method.** In the same menu, **Make with Warp** provides preset styles and bend values. **Make with Mesh** creates a rectangular grid with the specified rows and columns.

![Make with Top Object · Live type and closed path · Type conforms to the envelope](./assets/setup.svg)

3. **Edit the source.** Choose `Object > Envelope Distort > Edit Contents`. Use **Type (T)** to change live text or **Direct Selection (A)** to edit the underlying paths.
4. **Reshape.** Click **Edit Envelope** in the **Control** panel. Drag anchors with **A** or add points with **Mesh (U)**. For a new grid use **Reset with Mesh** and **Maintain Envelope Shape**. Start with 2 rows × 3 columns for broad bends.
5. **Remove the envelope.** **Release** separates the undeformed source and envelope shape. **Expand** preserves the distorted result and removes the editable envelope.

![Two levels of editing · Edit Contents · change the word · Edit Envelope · move a mesh point](./assets/result.svg)
