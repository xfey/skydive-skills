---
name: unity-import-presets
title: "预设排除项与导入器默认筛选"
description: "保存部分导入设置，依次叠加通用默认值与路径专用预设。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "Presets", "Preset Manager", "Filter", "Importer"]
sources:
  - title: "Unity 6 · Create presets to save and reuse settings"
    url: "https://docs.unity3d.com/cn/current/Manual/presets-creating-using.html"
  - title: "Unity 6 · 预设管理器"
    url: "https://docs.unity3d.com/cn/current/Manual/class-PresetManager.html"
---

# 预设排除项与导入器默认筛选

**Inspector → Select Preset → Create New**

保存部分导入设置，依次叠加通用默认值与路径专用预设。

- 选择导入的资源，单击导入器顶部预设选择器，将当前设置保存为预设资源。

- 选中预设，右键属性选 **Exclude Property**。应用时排除字段保留目标值。

- 在同类导入器的选择器中点预设预览，关闭选择器后点 **Apply** 重新导入。

![Preset 包含字段 · Filter 匹配路径 · Reset 已有资源](./assets/controls.svg)

- 进入 **Edit → Project Settings → Preset Manager → Add Default Preset**，选择导入器类型并指定资源。

- 通用项的 **Filter** 留空，专用项可填 `glob:"Art/*.fbx"`。匹配项从上到下应用，后项覆盖同名字段。

- 首次导入时使用默认预设。已有资源用导入器 **Reset** 再 **Apply**，单独 Reimport 会保留已保存设置。
