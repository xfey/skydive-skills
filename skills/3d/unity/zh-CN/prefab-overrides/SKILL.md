---
name: unity-prefab-overrides
title: "应用与还原预制件实例覆盖"
description: "追踪改动字段对应的资源，选择属性、组件或整个实例作为操作范围。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Prefab", "Overrides", "Apply All", "Revert"]
sources:
  - title: "Unity 6 · 实例覆盖"
    url: "https://docs.unity3d.com/cn/current/Manual/PrefabInstanceOverrides.html"
  - title: "Unity 6 · Prefab instance Inspector reference"
    url: "https://docs.unity3d.com/cn/current/Manual/prefab-instance-inspector-reference.html"
---

# 应用与还原预制件实例覆盖

**Hierarchy → Prefab instance → Inspector → Overrides**

追踪改动字段对应的资源，选择属性、组件或整个实例作为操作范围。

- 选中最外层根对象，展开已改组件，并排比较资源与实例值。

- 粗体属性名与蓝色边线表示覆盖。资源之后再改该属性，实例仍保留本地值。

- 右键属性名，按目标名称选 **Apply to Prefab**。继承该字段的其他实例随之更新。

![Override 资源 2 · 实例 5 · Apply 资源 5 · 实例 5 · Revert 资源 2 · 实例 2](./assets/controls.svg)

- **Revert** 仅撤销这处差异并恢复继承。要处理同一组件的多个字段，可在 **Overrides** 选该组件。

- **Apply All** 将可应用的差异连同结构变化写入外层预制件。**Revert All** 则丢弃实例差异。

- 根对象的位置与旋转属于放置数据，批量应用时会排除。嵌套覆盖应逐项看清写入目标。
