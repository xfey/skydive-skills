---
name: unity-addressables-groups
title: "Addressables 分组、资源包打包与配置文件"
description: "控制资源如何合包，按配置解析本地或远程构建与加载路径。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Addressables", "Groups", "Profiles", "Bundle Mode"]
sources:
  - title: "Addressables 2.2 · Addressables Groups window reference"
    url: "https://docs.unity3d.com/Packages/com.unity.addressables@2.2/manual/GroupsWindow.html"
  - title: "Addressables 2.2 · Set a build and load path"
    url: "https://docs.unity3d.com/Packages/com.unity.addressables@2.2/manual/profiles-build-load-paths.html"
---

# Addressables 分组、资源包打包与配置文件

**Window → Asset Management → Addressables → Groups**

控制资源如何合包，按配置解析本地或远程构建与加载路径。

- 安装 Addressables 2.x 后首次打开时创建设置。将资源拖入组，编辑 **Address** 地址键。

- 选组并展开 **Content Packing & Loading**。**Bundle Mode → Pack Together** 合并条目，场景仍与其他资源分包。

- **Pack Separately** 按条目分包便于单独更新。**Pack Together By Label** 按不同标签组合分包。

![Groups 资源地址 · Bundles 打包方式 · Profile 构建与加载](./assets/controls.svg)

- 打开 **Window → Asset Management → Addressables → Profiles**。用 **Create → Profile** 复制配置并修改远程路径变量。

- 为各组选择 **Build & Load Paths**。Build Path 指向构建输出目录，Load Path 指向运行时位置，如托管网址。

- 在 Groups 切换活动 **Profile** 后选 **Build → New Build → Default Build Script**。将远程产物发布到对应加载位置。
