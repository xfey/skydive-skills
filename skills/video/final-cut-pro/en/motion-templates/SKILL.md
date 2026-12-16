---
name: final-cut-pro-motion-templates
title: "Motion title templates and published controls"
description: "Expose reusable title controls and protect the opening and closing animation."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Motion Templates", "Publish", "Build In"]
sources:
  - title: "Apple · Modify titles in Motion"
    url: "https://support.apple.com/guide/final-cut-pro/modify-titles-in-motion-ver1934c6b94/mac"
  - title: "Apple · Manage Motion content"
    url: "https://support.apple.com/guide/final-cut-pro/manage-motion-content-ver37e11fb98/mac"
  - title: "Apple · Publish controls to Final Cut Pro"
    url: "https://support.apple.com/guide/motion/publish-controls-to-final-cut-pro-motna47583a5/mac"
  - title: "Apple · Add template markers"
    url: "https://support.apple.com/guide/motion/add-template-markers-motn141bc9de/mac"
---

# Motion title templates and published controls

A published parameter becomes editable in Final Cut Pro. Template markers control how duration changes stretch the animation.

1. Open Titles and Generators (**⌥⌘1**). **⌃-click** the title and choose `Open a Copy in Motion`. This requires Motion on the Mac.

2. In Motion open the animation menu beside a parameter and choose `Publish`. Select the Project object to rename and order the published controls.

![Template timing at two durations · Build In / Stretch / Build Out](./assets/diagram.svg)

3. Set project markers at the end of the intro and start of the outro. Assign the Build In and Build Out marker types so the middle absorbs duration changes.

4. Use `File > Save As` in Motion, set a name and category, then click Publish. Apply the new title in Final Cut Pro and open its Title inspector.

5. For transfer use **⌃⌘J** and set Motion Content to In Library. Choose `File > Consolidate Motion Content`. Third-party plug-ins still require installation.
