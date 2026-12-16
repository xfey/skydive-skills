---
name: unreal-engine-scene-statistics
title: "场景统计与烘焙资产审计"
description: "区分已加载场景资源、光照构建开销与打包资产大小。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "Statistics", "Texture Stats", "Primitive Stats", "Lighting Build Info", "Asset Audit"]
sources:
  - title: "Epic Games · 虚幻引擎关卡编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/level-editor-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 资产管理"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/asset-management-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎Stat命令"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
---

# 场景统计与烘焙资产审计

**关卡编辑器 → 工具 → 审计 → 统计数据（Statistics）**

区分已加载场景资源、光照构建开销与打包资产大小。

- 在报告下拉框选**图元统计**。按可用选项选择已加载关卡或选区范围。切换世界分区加载区域后刷新。

- 按实例数量和实例三角形总量排序查找重复几何。结合 `stat rhi` 的绘制调用检查分段与材质。

- 切到**纹理统计**。比较当前与完全加载内存、分辨率及纹理组。当前驻留量随流送改变。

![纹理 / 驻留 · 图元 / 实例 · 资产审计 / 磁盘](./assets/controls.svg)

- 静态光照构建后选**光照构建信息**查看各对象构建成本与光照贴图使用情况。纯动态Lumen场景没有相应烘焙结果。

- 用**工具 → 审计 → 资产审计**选择已烘焙平台估算磁盘占用。资产上的**大小贴图**可查看贡献总量的依赖。

- 各审计视图统计的范围不同。纹理流送会改变驻留内存而不改动已烘焙数据。修改压缩后重新烘焙，才能比较新的磁盘占用。
