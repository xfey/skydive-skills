---
name: unreal-engine-material-statistics
title: "Material preview, shader statistics and platform costs"
description: "Compare shader variants on a specific target and separate compile errors from scene overdraw."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Editor", "Platform Stats", "Shader Complexity"]
sources:
  - title: "Epic Games · Unreal Engine Material Editor UI"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-material-editor-ui?application_version=5.6"
  - title: "Epic Games · Viewport Modes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# Material preview, shader statistics and platform costs

**Material Editor → Window → Stats and Platform Stats**

Compare shader variants on a specific target and separate compile errors from scene overdraw.

- Select a preview primitive or the selected Content Browser mesh in the preview toolbar. Use a planar surface for UV checks and curved geometry for normal response.

- Right-click an intermediate expression → **Start Previewing Node** to isolate its output. Stop previewing the node to restore the full material.

- Open **Stats** after compilation. Read shader instruction and sampler counts alongside errors. Follow the indicated expression when a pin type or sampler is incompatible.

![Preview / Expression · Stats / Instructions · Platform / Variants](./assets/controls.svg)

- In **Platform Stats → Settings** choose target shader platforms and quality levels. A missing offline compiler can leave a target without instruction counts.

- Compare the same pass and quality tier before and after a switch change. In the level use **Shader Complexity** to include repeated pixel coverage and GPU profiling for elapsed time.
