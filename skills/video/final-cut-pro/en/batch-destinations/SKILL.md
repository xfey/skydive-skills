---
name: final-cut-pro-batch-destinations
title: "Batch sharing and destination bundles"
description: "Combine several source items with several delivery presets."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Batch Share", "Bundle", "Destinations"]
sources:
  - title: "Apple · Batch sharing"
    url: "https://support.apple.com/guide/final-cut-pro/batch-sharing-verd4e0cf686/mac"
  - title: "Apple · Create share destinations"
    url: "https://support.apple.com/guide/final-cut-pro/create-share-destinations-ver9fd008a21/mac"
  - title: "Apple · Bundle destination"
    url: "https://support.apple.com/guide/final-cut-pro/bundle-destination-verd8bed3071/mac"
  - title: "Larry Jordan · Batch Export"
    url: "https://larryjordan.com/articles/final-cut-pro-x-10-4-4-batch-export/"
---

# Batch sharing and destination bundles

Batch sharing multiplies inputs. A bundle multiplies outputs for each input.

1. Open `Final Cut Pro > Settings > Destinations` (**⌘,**). Choose Add Destination and double-click Bundle. Drag the required destinations inside.

2. Configure each destination separately. **⌃-click** the bundle and choose Make Default if **⌘E** should invoke it.

![Three inputs × two destinations · Project / Master / Review copy](./assets/diagram.svg)

3. In the browser select several projects together or several clips together. Use `File > Share` and select the bundle. Three projects with two destinations create six outputs.

4. When frame rates, sizes or role settings differ, shared controls can be unavailable. Set each project’s active roles and caption language in the Timeline Index before submitting the batch.
