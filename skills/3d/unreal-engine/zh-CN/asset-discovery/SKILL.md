---
name: unreal-engine-asset-discovery
title: "筛选器、集合与依赖大小"
description: "聚合同类资产，追踪选定资产的空间占用来自哪些依赖。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Content Browser", "Collections", "Reference Viewer", "Size Map"]
sources:
  - title: "Epic Games · 虚幻引擎中的筛选器和集合"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/filters-and-collections-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中查找资产引用"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/reference-viewer-in-unreal-engine?application_version=5.6"
---

# 筛选器、集合与依赖大小

**窗口 → 内容浏览器 → 内容浏览器1 → 筛选器**

聚合同类资产，追踪选定资产的空间占用来自哪些依赖。

- 选择源文件夹并添加资产类型筛选器。多个类型会扩大匹配范围，再用搜索文本缩小结果。

- 创建**集合**后拖入资产即可记录成员，无需移动文件。用**保存搜索**创建动态集合，按查询条件更新。

- 右键单击资产 → **引用查看器**。左侧是引用它的资产，右侧是它的依赖。双击节点可切换中心。

![集合 / 成员 · 引用 / 方向 · 大小贴图 / 占用](./assets/controls.svg)

- 长引用链可提高**搜索深度限制**，列被截断时提高**搜索广度限制**。分别切换硬引用与软引用显示。

- 右键选择**大小贴图（Size Map）**，按可用选项切换磁盘大小与内存大小。不同根资产可能共用依赖，逐图相加会重复计数。
