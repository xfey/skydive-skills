---
name: after-effects-mogrt-protected-time
title: "Essential Graphics and responsive timing in MOGRTs"
description: "Expose editable properties and protect animation intervals when a template changes duration in Premiere."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["MOGRT", "Responsive Design - Time", "Essential Graphics", "Premiere"]
sources:
  - title: "Create Motion Graphics templates with Essential Graphics panel"
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/work-with-motion-graphics-templates/creating-motion-graphics-templates.html"
  - title: "Create and work with responsive design - time in After Effects."
    url: "https://helpx.adobe.com/after-effects/desktop/motion-graphics/add-responsive-design/responsive-design.html"
  - title: "School of Motion • How to Use the Essential Graphics Panel"
    url: "https://schoolofmotion.com/blog/essential-graphics-panel"
---

# Essential Graphics and responsive timing in MOGRTs

Responsive Design – Time preserves the duration of protected regions. Unprotected intervals absorb changes to a template’s duration.

1. In `Window > Essential Graphics` choose the delivery composition under **Primary**. Drag **Source Text** and a shape’s **Fill > Color** from the Timeline into the panel. Rename the controls for the editor.

2. Set the work area around the animation to preserve. Choose `Composition > Responsive Design - Time > Create Protected Region from Work Area`.

![Protected regions · Intro • 12f · Flexible hold · Outro • 12f](./assets/diagram.svg)

3. Alternatively choose **Create Intro** or **Create Outro** for an initial **15%** region at either end. Drag the blue region edges to include the relevant keys. Leave a flexible interval and restore the full work area.

4. At a representative frame click **Set Poster Time**, then **Export Motion Graphics Template**. Select **Local Drive** to save the `.mogrt`.

5. In Premiere, install the template in **Graphics Templates**. Trim the instance in the sequence to retime unprotected intervals. Audio inside the template does not stretch with those intervals.
