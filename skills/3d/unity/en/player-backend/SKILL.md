---
name: unity-player-backend
title: "Player Settings, IL2CPP and managed stripping"
description: "Choose a target backend and distinguish linker aggressiveness from native build configuration."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Player Settings", "IL2CPP", "Mono", "Managed Stripping Level"]
sources:
  - title: "Unity 6 · Player project settings reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-PlayerSettings.html"
  - title: "Unity 6 · IL2CPP scripting back end"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/scripting-backends-il2cpp.html"
  - title: "Unity 6 · Configure managed code stripping"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/managed-code-stripping-configure.html"
---

# Player Settings, IL2CPP and managed stripping

**Edit → Project Settings → Player → Other Settings**

Choose a target backend and distinguish linker aggressiveness from native build configuration.

- Select the target platform tab. Check for Player Settings overrides on the active Build Profile before editing global defaults.

- In **Configuration → Scripting Backend** choose a supported backend. **Mono** offers fast iteration where available. **IL2CPP** converts managed assemblies to C++ for native compilation.

- For IL2CPP use the matching platform toolchain. Where shown, **C++ Compiler Configuration** selects Debug, Release or Master native optimization and debugging tradeoffs.

![Linker Managed stripping · IL2CPP Native compile · Player Target build](./assets/controls.svg)

- Open **Optimization → Managed Stripping Level**. Disabled is Mono-only. Minimal retains user code and targets unused library code.

- **Medium** and **High** analyze more aggressively. A smaller build can lose types reached only through dynamic lookup. **Strip Engine Code** separately removes unused engine modules when available.

- Build identical scene lists with two levels and compare output size and runtime loading on the target. Keep Development Build and architecture constant for the comparison.
