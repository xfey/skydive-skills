---
name: premiere-pro-mogrt-media-replacement
title: "Replace MOGRT media and choose local or shared titles"
description: "Install a template, fit an image into an exposed slot and choose how title changes propagate."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["MOGRT", "Graphics Templates", "media replacement", "source graphic", "Essential Graphics"]
sources:
  - title: "Install Motion Graphics templates in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/use-motion-graphics-templates/install-motion-graphics-templates.html"
  - title: "Customize Motion Graphics templates in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/use-motion-graphics-templates/customize-motion-graphics-templates.html"
  - title: "Media replacement in Motion Graphics templates | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/use-motion-graphics-templates/media-replacement-in-motion-graphics-templates.html"
  - title: "Create source graphics in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/create-source-graphics.html"
---

# Replace MOGRT media and choose local or shared titles

Use independent template instances for speaker names. Use a Premiere source graphic for a repeated program title.

1. In **Window > Graphics Templates > My Templates** click **Install Motion Graphics Template**, choose the .mogrt and drag its thumbnail to V2. This is the browsing side of the former Essential Graphics panel.
2. Select the timeline instance and open **Window > Properties**. Edit its exposed text and color. For a second speaker drag another instance from the browser.

![Replace only the exposed image slot](./assets/before-after.png)

3. For templates with **Media Replacement**, drag a logo from **Project** onto the placeholder thumbnail in **Properties**. Adjust the replacement’s scale and position inside the slot to preserve the border.
4. If no media thumbnail appears, the author has not exposed a slot. Moving the entire graphic moves its text and frame together. Use a template with a replaceable image for this layout.
5. For a shared title created with **T** in Premiere, select it and choose **Graphics and Titles > Upgrade to Source Graphic**. Reuse the new Project item. Text edits now update all its instances.

![Which text changes propagate?](./assets/instances.svg)
