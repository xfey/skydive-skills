---
name: blender-library-overrides
title: "库重写、本地编辑与层级重新同步"
description: "选择性重写关联属性，区分重置本地修改与重新同步源层级。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["关联", "库重写", "重新同步", "集合"]
sources:
  - title: "Blender 4.5 · 关联与追加"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/linked_libraries/link_append.html"
  - title: "Blender 4.5 · 库重写"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/linked_libraries/library_overrides.html"
---

# 库重写、本地编辑与层级重新同步

库重写保留源引用，在本地保存支持的修改。追加则创建独立副本。

- 用 **文件 → 关联** 进入工程，选择根 **Collection**。关联完整层级可保留骨架与网格的依赖关系。

- 物体模式选关联实例，打开 **物体 → 库重写 → 生成** 或 **F3 → 创建库重写**。大纲视图也可右击集合使用 **库重写** 菜单。

- 子级也需编辑时，在大纲视图选 **选中 & 内容**。只为维持关系自动生成的依赖项可能仍不可编辑。

![两种更新范围](./assets/controls.svg)

- **库重写 → 重置** 恢复源值并保留重写。依赖允许时，**清除** 可让数据回到关联状态。

- 重开文件通常自动同步层级。关系过期时用 **大纲视图 → 库重写 → 排除故障 → 重新同步**。源项被删除时，对应本地重写也可能移除。
