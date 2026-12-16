---
name: premiere-pro-responsive-lower-third
title: "Responsive Design: Layer Pinning and Protected Intro and Outro"
description: "Pin layer edges to text or frame bounds and preserve animation timing as a graphic changes length."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["responsive design", "Pin To", "protected regions", "MOGRT", "Essential Graphics"]
sources:
  - title: "Create responsive graphics in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/create-responsive-graphics.html"
  - title: "Preserve intro and outro animations in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/preserve-intro-outro-animations-while-creating-responsive-design-graphics.html"
  - title: "Animate layers using Properties panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
  - title: "Export graphics as Motion Graphics templates in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/export-graphic-as-a-motion-graphics-template.html"
---

# Responsive Design: Layer Pinning and Protected Intro and Outro

Position constraints respond to layout changes. Protected time ranges control which part stretches during trimming.

1. Use **T** to create text. Add a shape in the same graphic and reorder layers in **Window > Properties**. Set the initial padding by sizing the shape around the text.

2. Select the shape and choose **Responsive Design – Position > Pin To**. Pick the text layer or video frame. Pin one edge to follow that side or opposing edges to maintain both margins as the target resizes.

![Four pinned edges keep the padding](./assets/before-after.png)

3. With the graphic selected, press **Shift+5** and animate **Effect Controls > Vector Motion > Position**. Identify the intervals from the head and tail that contain the animation.

4. In **Properties** set **Intro duration** and **Outro duration** to cover those intervals. Drag the graphic edge. The flexible middle equals total duration minus both protected ranges.

5. Select just this Premiere graphic, right-click **Export As Motion Graphics Template** and save the .mogrt. This command is unavailable for imported After Effects templates.

![Only the middle stretches](./assets/protected.svg)
