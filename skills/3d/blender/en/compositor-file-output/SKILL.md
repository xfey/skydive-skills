---
name: blender-compositor-file-output
title: "File Output slots, multilayer EXR and compositor outputs"
description: "Write intermediate passes independently of the main render and map 4.5 output slots to 5.0 image inputs."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["File Output", "OpenEXR MultiLayer", "Composite", "Group Output"]
sources:
  - title: "Blender 4.5 · File Output Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/output/file_output.html"
  - title: "Blender 5.0 · File Output Node"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/output/file_output.html"
  - title: "Blender 5.0 · Group Output"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/output/group_output.html"
  - title: "Blender 4.5 · Supported Graphics Formats"
    url: "https://docs.blender.org/manual/en/4.5/files/media/image_formats.html"
---

# File Output slots, multilayer EXR and compositor outputs

File Output writes files during rendering. Viewer previews the node result. The main compositor output determines the render result.

- In the Compositor use **Shift+A → File Output**. Branch from **Render Layers** or any processed image. Keep the final image connected to the main output as well.

- In **4.5** enable **Use Nodes**, set **Base Path** and edit file slots in **N → Node**. A relative base such as `//passes/` resolves beside the saved blend-file. Give each file slot a distinct subpath.

- In **5.0** choose **New**, set **Directory** and **File Name**, then drag outputs onto the blank socket. Image names distinguish files and the frame number identifies sequence frames.

![Two independent destinations](./assets/controls.svg)

- Choose **OpenEXR MultiLayer** to store multiple named layers in one file per frame. Keep Z and vector passes linear. Use 32-bit float when half precision cannot represent the required range.

- For the main image use **Composite** in 4.5 or the first image input of the active **Group Output** in 5.0. **F12** renders the current frame and writes connected file outputs.
