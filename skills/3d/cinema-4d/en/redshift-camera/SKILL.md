---
name: cinema-4d-redshift-camera
title: "Redshift exposure, focus, Bloom and LUTs"
description: "Decouple optical blur from brightness or use physical camera exposure, then apply lens and color effects."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Exposure", "LUT", "Redshift", "Optical", "Bokeh", "Post FX"]
sources:
  - title: "Redshift · Redshift Camera Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_Camera_Object.html"
  - title: "Redshift · Bokeh"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Bokeh.html"
  - title: "Redshift · PostFX"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/PostFX.html"
---

# Redshift exposure, focus, Bloom and LUTs

Decouple optical blur from brightness or use physical camera exposure, then apply lens and color effects.

- In **Redshift Camera → Optical → Exposure Type** select EV Only for independent brightness. Filmic links exposure to ISO, aperture and shutter time. Doubling ISO adds one stop in Filmic mode.

- Enable **Depth of Field → Bokeh**. Set Focus Distance with the viewport handle or link a focus object. Disable Auto Focus Distance for explicit control. Display the Focus Plane in a side view.

![Optical (EV Only · Filmic) · Bokeh (f2.8 → f8) · Post FX (Bloom + LUT)](./assets/controls.svg)

- At fixed framing f/2.8 gives shallower focus than f/8. Adjust diaphragm blades for highlight shape. Closing the aperture in Filmic mode also reduces exposure.

- Under **Lens Effects** enable Bloom and isolate highlights with Threshold. Load a LUT under **Color Correction**, match its expected log or display input and adjust Intensity. Avoid applying the same look twice in post.
