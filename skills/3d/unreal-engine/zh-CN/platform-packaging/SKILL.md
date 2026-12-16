---
name: unreal-engine-platform-packaging
title: "烘焙内容、打包构建与容器选择"
description: "准备平台专用内容并生成开发或发布版本。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "Platforms", "Cook Content", "Shipping", "Pak", "IoStore"]
sources:
  - title: "Epic Games · 打包你的项目"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/packaging-your-project?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的内容烘焙"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cooking-content-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎项目设置的项目分段"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/project-section-of-the-unreal-engine-project-settings?application_version=5.6"
---

# 烘焙内容、打包构建与容器选择

**关卡编辑器工具栏 → 平台 → Mac或Windows → 二进制文件配置**

准备平台专用内容并生成开发或发布版本。

- 选择当前主机与SDK支持的已安装目标。**使用项目设置**沿用项目设置 → 打包 → 构建配置。显式平台选择可覆盖它。

- **开发**保留分析和控制台工具供测试。**发布**移除许多诊断与控制台命令。发布版本需提供应用内退出方式。

- 使用**内容管理 → 烘焙内容**为平台转换资产与着色器。仅烘焙不会组装可运行的发行目录。

![烘焙 / 目标数据 · 暂存 / 收集 · 打包 / 容器](./assets/controls.svg)

- 在**打包**中启用**使用Pak文件**归档。**使用Io Store**以.ucas存储包数据，以.utoc存储元数据。辅助.pak可同时存在。

- 选**平台 → 目标 → 打包项目**，指定输出目录并查看输出日志。打包负责编译、烘焙及暂存依赖。分发时保留完整输出目录。
