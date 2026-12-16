---
name: photoshop-composite-lighting-and-shadows
title: "Match composite lighting and build contact shadows"
description: "Match a cutout to its surroundings with clipped Curves, then separate contact, ambient and cast shadows."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [compositing, light matching, contact shadow, color matching, clipping mask]
sources:
  - title: "Create and manage clipping masks in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "Adjust color and tone with Curves adjustment"
    url: "https://helpx.adobe.com/photoshop/using/curves-adjustment.html"
  - title: "Color Match Images in Photoshop: 4 Easy Steps"
    url: "https://phlearn.com/tutorial/how-to-color-match-images-in-photoshop/"
  - title: "Create Shadows in Photoshop from Scratch: 6 Epic Techniques"
    url: "https://phlearn.com/tutorial/create-shadows-photoshop/"
---

# Match composite lighting and build contact shadows

Use a nearby object under the same light as a reference for shadow direction, edge softness and color. Scale the pixel ranges below in proportion to the long edge, using 3000 px as the baseline.

1. Add a temporary `Layer > New Adjustment Layer > Black & White` at the top. Directly above the cutout add `Layer > New Adjustment Layer > Curves`. Choose `Layer > Create Clipping Mask` with **Option+Cmd+G** (Windows **Alt+Ctrl+G**). Set the curve to **Luminosity**.
2. Compare similar materials in `Window > Info`. Sample shadows and highlights separately. For each pair, use the cutout reading as RGB **Input** and the reference reading as **Output**. Hide the check layer.
3. Insert a second clipped Curves layer above the first. Set **Color** mode. For a cool cutout in warm light, try **Red 128→136** and **Blue 128→120**. Match a neutral patch in the scene.

![Two clipped curves above the subject and three shadows below](./assets/stack.svg)

4. Under the cutout, make three transparent layers with **Shift+Cmd+N** (Windows **Shift+Ctrl+N**). Set each to **Multiply**. Sample a local shadow with **Eyedropper (I)**. Use a soft **Brush (B)** for the first two.
   - **Contact, 60–80%**. Draw a tight 2–5 px seam only where the object touches the ground.
   - **Ambient, 20–35%**. Paint a broader 20–50 px cushion around the base.
   - **Cast, 30–50%**. **Cmd-click** (Windows **Ctrl-click**) the cutout mask to load its silhouette. Fill on the cast layer with the sampled foreground color using **Option+Delete** (Windows **Alt+Backspace**). Deselect with **Cmd+D** (Windows **Ctrl+D**).
5. Use **Cmd+T** (Windows **Ctrl+T**), right-click **Distort** and project the cast shadow away from the light source, keeping the contact edge fixed. Apply `Filter > Blur > Gaussian Blur` at **6–15 px**. Fade the far end with black on a white layer mask.

![Overhead diagram of the narrow seam, wider ambient shade and projected shadow](./assets/shadows.svg)

![A cool floating object matched to a warm surface with layered shadows](./assets/before-after.png)
