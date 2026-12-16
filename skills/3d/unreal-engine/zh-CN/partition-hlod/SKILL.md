---
name: unreal-engine-partition-hlod
title: "世界分区HLOD代理层"
description: "源单元卸载后，继续显示远处静态几何体的代理。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "HLOD Layer", "Instancing", "Build HLODs"]
sources:
  - title: "Epic Games · 虚幻引擎中的世界分区 - 分层细节级别"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的世界分区"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# 世界分区HLOD代理层

**内容浏览器 → 添加 → 杂项 → HLOD层**

源单元卸载后，继续显示远处静态几何体的代理。

- 重复网格体可将**层类型**设为**实例化**，使用精度最低的LOD。材质差异会限制批处理。

- **合并的网格体**组合资产，**简化的网格体**还会减面。检查材质烘焙与纹理分辨率对远景轮廓、色彩的影响。

- 为适用的静态Actor指定 **HLOD层**并启用**在HLOD中包含Actor**。未单独指定的参与者使用世界默认HLOD层。

![实例化 / 复用 · 合并 / 组合 · 简化 / 减面](./assets/controls.svg)

- 使用空间哈希时调整代理层单元大小和加载范围。运行时哈希集（Runtime Hash Set）通过分区的HLOD设置管理这些距离。

- 更改源内容后选**构建 → 构建HLOD**。运行时用 `wp.Runtime.HLOD 0` 比较远景，再用 `wp.Runtime.HLOD 1` 恢复。
