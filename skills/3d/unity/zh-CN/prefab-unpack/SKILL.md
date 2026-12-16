---
name: unity-prefab-unpack
title: "嵌套预制件与变体的解压缩层级"
description: "解除外层实例关联、保留变体基础链接，或一次移除所有嵌套预制件连接。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Prefab", "Unpack", "Unpack Completely", "Variant"]
sources:
  - title: "Unity 6 · 解压缩预制件实例"
    url: "https://docs.unity3d.com/cn/current/Manual/UnpackingPrefabInstances.html"
  - title: "Unity 6 · 嵌套预制件"
    url: "https://docs.unity3d.com/cn/current/Manual/NestedPrefabs.html"
---

# 嵌套预制件与变体的解压缩层级

**Hierarchy → right-click instance root → Prefab → Unpack**

解除外层实例关联、保留变体基础链接，或一次移除所有嵌套预制件连接。

- 选择外层场景实例。若当前选中嵌套对象，先沿层级找到需要解除关联的根节点。

- 普通预制件执行 **Unpack** 后根节点变为普通游戏对象。当前组件值和新增子项原样保留。

- 源资源仍在 Project 中。后续修改不再通过已解除的链接传递，其他关联实例仍会更新。

![Nested 内外层均链接 · Unpack 保留子级链接 · Completely 全部解除关联](./assets/controls.svg)

- 单层解压缩后，嵌套预制件保留自身链接。选蓝色子根节点查看 **Open**、**Select** 和 **Overrides**。

- 对 **Prefab Variant** 解压缩一次会留下基础预制件的实例。变体差异成为该基础实例的覆盖项。

- 选 **Prefab → Unpack Completely** 一次移除所有嵌套和基础链接。材质、网格等资源引用仍共享。
