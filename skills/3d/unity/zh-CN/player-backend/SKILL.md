---
name: unity-player-backend
title: "播放器设置、IL2CPP 与托管代码剥离"
description: "选择目标后端，分清链接器剥离强度与原生构建配置。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Player Settings", "IL2CPP", "Mono", "Managed Stripping Level"]
sources:
  - title: "Unity 6 · 播放器"
    url: "https://docs.unity3d.com/cn/current/Manual/class-PlayerSettings.html"
  - title: "Unity 6 · IL2CPP 概述"
    url: "https://docs.unity3d.com/cn/current/Manual/scripting-backends-il2cpp.html"
  - title: "Unity 6 · Configure managed code stripping"
    url: "https://docs.unity3d.com/cn/current/Manual/managed-code-stripping-configure.html"
---

# 播放器设置、IL2CPP 与托管代码剥离

**Edit → Project Settings → Player → Other Settings**

选择目标后端，分清链接器剥离强度与原生构建配置。

- 选择目标平台标签。修改全局默认值前检查活动构建配置是否覆盖播放器设置。

- 在 **Configuration → Scripting Backend** 选受支持后端。可用时 **Mono** 适合快速迭代，**IL2CPP** 将托管程序集转换成 C++ 再原生编译。

- IL2CPP 需对应平台工具链。若显示 **C++ Compiler Configuration**，可选 Debug、Release 或 Master，权衡原生优化和调试能力。

![Linker 托管剥离 · IL2CPP 原生编译 · Player 目标产物](./assets/controls.svg)

- 打开 **Optimization → Managed Stripping Level**。Disabled 仅适用 Mono。Minimal 保留用户代码，主要剥离未使用的库代码。

- **Medium** 与 **High** 更激进，可能移除仅动态查找的类型。可用时 **Strip Engine Code** 另行移除未用引擎模块。

- 用两档剥离级别构建相同场景列表，对比产物大小与目标机加载表现。比较时保持开发构建选项和架构一致。
