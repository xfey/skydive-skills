---
name: unreal-engine-partition-streaming
title: "World Partition 区域与流送源"
description: "加载待编辑单元，并设置运行时随视点流送的范围。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "World Partition", "Loading Range", "Streaming Source"]
sources:
  - title: "Epic Games · 虚幻引擎中的世界分区"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# World Partition 区域与流送源

**窗口 → 世界分区 → 世界分区编辑器**

加载待编辑单元，并设置运行时随视点流送的范围。

- 在网格上拖出矩形（按住Shift对齐单元），右键选**按所选项加载区域**。选中区域后用**卸载所选区域**释放它。

- 在**世界设置 → 世界分区**启用流送。**单元大小**控制分割粒度，**加载范围**按世界单位设置流送源覆盖距离。

- 在Actor上取消**空间化加载（Is Spatially Loaded）**可忽略距离。运行时数据层仍能控制加载，硬引用可能令多个Actor一同加载。

![网格 / 编辑区域 · 半径 / 加载单元 · 流送源 / 跟随玩家](./assets/controls.svg)

- 玩家控制器通常提供流送源。为另一位置添加**世界分区流送源**组件。目标状态选已加载可预取，选已激活则显示。

- 运行时可用 `wp.Runtime.ToggleDrawRuntimeHash2D` 查看空间哈希叠层。移动流送源测试运行时覆盖范围，编辑器加载框只影响编辑。

- 双击网格将视口摄像机移到该位置。按 **⇧+双击（Shift+双击）** 从该位置启动编辑器内运行。
