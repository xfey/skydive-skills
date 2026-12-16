---
name: affinity-photo-channels-spare-alpha
title: "Composite channels, spare channels and alpha"
description: "Store grayscale coverage, combine it with a pixel selection and route the result into an editable mask."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Alpha", "Pixel Selection", "Channels", "Spare channel", "New Mask Layer"]
sources:
  - title: "Affinity Photo 2 · Using channels"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Channels/usingChannels.html"
  - title: "Affinity Photo 2 · Editing channels"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Channels/channelsSelectingEditing.html"
  - title: "Affinity Photo 2 · Spare channels"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Channels/spareChannels.html"
  - title: "Affinity Photo 2 · Masking from channels"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Channels/maskingChannels.html"
---

# Composite channels, spare channels and alpha

Store grayscale coverage, combine it with a pixel selection and route the result into an editable mask.

1. In **Window > Channels**, the composite rows describe the document. Lower rows follow the selected layer. **Visible** controls display and **Editable** controls which channels receive edits.

2. Right-click a contrast-rich channel or **Pixel Selection** and choose **Create Spare Channel**. Rename this stored copy. Later edits to the source leave the copy unchanged.

![Composite channels, spare channels and alpha · Channels · Spare channel · New Mask Layer](./assets/controls.svg)

3. Right-click the spare and choose **Load to Pixel Selection**. Lighter values select more. Use **Subtract From Pixel Selection** to cut that coverage out of an existing selection.

4. Select the target and choose **Layer > New Mask Layer**. In Channels, right-click its mask alpha to **Invert** coverage. On the selected layer’s alpha row, use the context menu to fill the channel for full opacity or clear it for transparency.
