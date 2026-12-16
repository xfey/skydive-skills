---
name: unreal-engine-platform-packaging
title: "Cook content, package builds and choose containers"
description: "Prepare platform-specific content and assemble Development or Shipping output."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Platforms", "Cook Content", "Shipping", "Pak", "IoStore"]
sources:
  - title: "Epic Games · Packaging Your Project"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project?application_version=5.6"
  - title: "Epic Games · Cooking Content in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Project Section of the Unreal Engine Project Settings"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/project-section-of-the-unreal-engine-project-settings?application_version=5.6"
---

# Cook content, package builds and choose containers

**Level Editor toolbar → Platforms → Mac or Windows → Binary Configuration**

Prepare platform-specific content and assemble Development or Shipping output.

- Choose an installed target supported by the host and SDK. **Use Project Setting** follows Project Settings → Packaging → Build Configuration. An explicit platform choice overrides it.

- **Development** retains profiling and console tools for testing. **Shipping** removes many diagnostics and console commands. Include an in-app exit path for Shipping.

- Use **Content Management → Cook Content** to convert assets and shaders for that platform. Cooking alone does not assemble a runnable distribution.

![Cook / Target data · Stage / Collect · Package / Containers](./assets/controls.svg)

- Under **Packaging** enable **Use Pak File** for archives. **Use Io Store** stores package data in .ucas with .utoc metadata. Auxiliary .pak files can coexist.

- Choose **Platforms → target → Package Project**, select the output folder and follow the Output Log. Packaging builds, cooks and stages dependencies. Distribute the full staged output.
