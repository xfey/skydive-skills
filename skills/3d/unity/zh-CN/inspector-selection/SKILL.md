---
name: unity-inspector-selection
title: "选择回看、检视面板锁定与调试模式"
description: "保留先前选项并排比较，查看普通检视面板隐藏的序列化字段。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Inspector", "Selection History", "Properties", "Debug"]
sources:
  - title: "Unity 6 · 专属 Inspector"
    url: "https://docs.unity3d.com/cn/current/Manual/InspectorFocused.html"
  - title: "Unity 6 · 在 Inspector 中操作"
    url: "https://docs.unity3d.com/cn/current/Manual/InspectorOptions.html"
---

# 选择回看、检视面板锁定与调试模式

**Window → General → Inspector**

保留先前选项并排比较，查看普通检视面板隐藏的序列化字段。

- 未锁定的检视面板跟随选择。按住 **⌘**（Ctrl）单击可增减单项，共有属性支持批量编辑。

- 切换选择前点挂锁。通过 **⋮ → Add Tab → Inspector** 新增检视面板，拖到旁边停靠并排比较实时值。

- 切换选择前执行 **Assets → Properties** 或按 **Option+Shift+P**（Alt+P）。每个选中对象都可保留独立标签。

![Properties 保留标签 · Lock 锁定选项 · Debug 查看字段](./assets/controls.svg)

- 回到专属标签，选 **⋮ → Ping** 定位原对象。标签仅保留主动打开的项。搜索框内 **⌘Z**（Ctrl+Z）只能回退查询，无法回退对象选择。

- 从检视面板 **⋮ → Debug** 查看底层序列化字段和引用。自定义控件可能消失，部分字段只读。

- 选 **⋮ → Normal** 恢复组件专属界面。解除锁定后重新跟随当前选择。
