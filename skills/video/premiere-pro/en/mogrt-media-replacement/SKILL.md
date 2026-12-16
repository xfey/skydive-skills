---
name: premiere-pro-mogrt-media-replacement
title: "Graphics Templates: MOGRT Media Replacement and Source Graphics"
description: "Edit exposed template controls, fit replacement media and distinguish independent instances from shared graphics."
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

# Graphics Templates: MOGRT Media Replacement and Source Graphics

**Graphics Templates** browses templates. **Properties** edits the selected timeline instance. A Premiere source graphic shares content across uses.

1. In **Window > Graphics Templates > My Templates** click **Install Motion Graphics Template**, choose the .mogrt and drag its thumbnail to V2. This is the browsing side of the former Essential Graphics panel.

2. Select the graphic and open **Window > Properties**. The template author determines which text, colors and media are editable. Drag the template in again for an independent instance.

![Replace only the exposed image slot](./assets/before-after.png)

3. Under **Media Replacement**, drag a Project item onto the placeholder thumbnail in **Properties**. Adjust scale and position inside the slot to change only the replacement.

4. Fitting the whole image may leave empty margins. Filling the slot may crop edges. Without an exposed thumbnail, only the controls supplied by the author are available.

5. For a graphic created in Premiere, choose **Graphics and Titles > Upgrade to Source Graphic** and reuse the new Project item. Editing its text updates all linked instances.

![Which text changes propagate?](./assets/instances.svg)
