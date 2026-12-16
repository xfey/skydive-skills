---
name: photoshop-lens-blur-depth-map
title: "Lens Blur depth maps, focal distance and iris settings"
description: "Map distance to an alpha channel, select a focal value and adjust defocus, highlights and noise."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Lens Blur, depth map, alpha channel, bokeh]
sources:
  - title: "Create depth of field with lens blur in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/blur-sharpen-filters/create-depth-of-field-with-lens-blur.html"
  - title: "Create alpha channel masks in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/create-alpha-channel-masks.html"
  - title: "How to Change the focus of a photo in Photoshop, use Depth Maps for depth of field blur - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-change-the-focus-of-a-photo-in-photoshop-use-depth-maps-for-depth-of-field-blur/"
---

# Lens Blur depth maps, focal distance and iris settings

Lens Blur compares each depth value with **Blur Focal Distance**. Matching values remain sharp. The farther apart the values, the stronger the blur, up to the selected radius.

1. Duplicate the pixel layer with **Cmd+J** (Windows **Ctrl+J**). In `Window > Channels` click **Create new channel**, name it **Depth** and select it alone.
2. With **Gradient (G)** in **Classic Gradient** mode map near to far using black to white. A smooth gradient represents continuous depth. Fill a surface at one distance with a uniform gray.
3. To isolate the subject, switch to RGB, choose `Select > Subject`, reselect **Depth** and fill the selection with its depth value. **#808080** corresponds to **128**. Deselect with **Cmd+D** (Windows **Ctrl+D**).

![Depth map · Ground gradient, Subject at 128, Focal plane](./assets/diagram.svg)

4. Return to RGB and select the duplicate pixel layer. Choose `Filter > Blur > Lens Blur`. Set **Depth Map > Source** to the saved channel. Click the preview to set focus or enter **0–255** directly.
5. Under **Iris**, **Radius** sets blur size and **Shape** sets the aperture outline. Raise **Specular Highlights > Threshold** to restrict brightening to the lightest pixels. Use **Monochromatic** noise to restore grain.

![Depth values · Near plane, Focus example, Far plane](./assets/settings.svg)

![Depth of field illustrated before and after](./assets/before-after.png)
