---
name: unity-variants-nesting
title: "预制件变体与嵌套资源归属"
description: "区分继承属性与子资源链接，将覆盖写入正确层级。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Prefab Variant", "Nested Prefab", "Base"]
sources:
  - title: "Unity 6 · 预制件变体"
    url: "https://docs.unity3d.com/cn/current/Manual/PrefabVariants.html"
  - title: "Unity 6 · 嵌套预制件"
    url: "https://docs.unity3d.com/cn/current/Manual/NestedPrefabs.html"
---

# 预制件变体与嵌套资源归属

**Project → right-click Prefab → Create → Prefab Variant**

区分继承属性与子资源链接，将覆盖写入正确层级。

- 打开预制件变体，其根对象是基础预制件的实例。基础资源也可以是变体或导入模型。

- 在变体中修改组件并保存。未覆盖字段跟随基础资源，在变体内还原字段即可恢复继承。

- 将变体覆盖应用到基础资源会改写共享默认值。只需该分支生效时保存变体本身。

![Base 继承字段 · Variant 分支覆盖 · Nested 链接子项](./assets/controls.svg)

- 组合时将另一个预制件拖到当前预制件层级下。子项的蓝色图标表示仍独立链接资源。

- 在外层内改嵌套实例，差异保存在外层。单独打开子资源修改会影响所有继承它的实例。

- 场景实例中右键覆盖字段，查看可应用的资源名称。只有要共享子项默认值时才选内层资源。
