---
name: unreal-engine-texture-compression
title: "Texture color space, compression and mip generation"
description: "Preserve linear data and control distant detail through texture build settings."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["sRGB", "BC7", "DXT5", "Normalmap", "Mip Gen Settings"]
sources:
  - title: "Epic Games · Texture Asset Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Texture Format Support and Settings in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/texture-format-support-and-settings-in-unreal-engine?application_version=5.6"
---

# Texture color space, compression and mip generation

**Texture Editor → Details → Compression and Texture**

Preserve linear data and control distant detail through texture build settings.

- Enable **sRGB** for display-encoded base color. Disable it for roughness, metallic, ORM masks and normal maps so stored numbers sample as linear data.

- On desktop BC targets **Default** typically uses DXT1 without alpha or DXT5 with alpha. **Compress Without Alpha** discards that channel.

- Choose **Masks** for packed data or **BC7** for higher color quality on supported platforms. Inspect individual channels and compressed size.

![Color / sRGB · Masks / Linear · Mips / Less detail](./assets/controls.svg)

- Choose **Normalmap** for tangent normals, typically BC5 on desktop. Use **Flip Green Channel** if the source uses the opposite Y convention.

- **Mip Gen Settings → FromTextureGroup** inherits filtering. Preview individual mips before sharpening. Positive LOD Bias skips fine levels and can reduce cooked size.
