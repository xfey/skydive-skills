---
name: unreal-engine-level-instances
title: "关卡实例、打包型关卡Actor与OFPA"
description: "为重复组合选择编辑范围，并控制多人协作时的文件粒度。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Level Instance", "Packed Level Actor", "OFPA"]
sources:
  - title: "Epic Games · 虚幻引擎中的关卡实例化"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/level-instancing-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的\"一Actor一文件\""
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/one-file-per-actor-in-unreal-engine?application_version=5.6"
---

# 关卡实例、打包型关卡Actor与OFPA

**选择Actor → 右键 → 关卡 → 创建关卡实例**

为重复组合选择编辑范围，并控制多人协作时的文件粒度。

- 用**关卡实例**复用一组Actor。选**中心最小值 - Z**将枢轴点放在底部中央，或用**枢轴点Actor**指定成员。

- 保存新关卡。在实例上进入**编辑**，修改内容并提交更改，同源副本会一起更新。各实例的变换保持独立。

- **创建打包型关卡Actor**生成适合密集静态网格体组合的蓝图。组合包围盒过大时，整个打包型Actor可能常驻内存。

![实例 / 同步编辑 · 枢轴 / 摆放基准 · OFPA / 单独存储](./assets/controls.svg)

- 世界分区默认启用**一Actor一文件（OFPA）**。普通关卡可在窗口 → 世界设置 → 世界中勾选**使用外部Actor**并确认转换。

- 逐个转换已加载的子关卡。外部编辑器包减少地图文件冲突，烘焙时Actor数据重新写入关卡。
