---
name: unreal-engine-outliner-groups
title: "大纲视图文件夹、附加与组锁定"
description: "区分目录整理、父子变换关系与共用编辑枢轴点。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Outliner", "Group", "Allow Group Selection"]
sources:
  - title: "Epic Games · 虚幻引擎中的大纲视图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/outliner-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的Actor分组"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/grouping-actors-in-unreal-engine?application_version=5.6"
---

# 大纲视图文件夹、附加与组锁定

**窗口 → 大纲视图 → 选择Actor → 右键 → 移动到**

区分目录整理、父子变换关系与共用编辑枢轴点。

- 选择已有文件夹，或点击文件夹按钮新建。拖入文件夹后，各Actor的变换仍相互独立。

- 将Actor拖到另一Actor的行上可建立附加关系。移动父级会带动子级。用**分离（Detach）**解除关系。

- 选择同一关卡内的Actor，按 **⌘G（Ctrl+G）** 分组。锁定组绕共用枢轴点变换。重新分组可能替换原组。

![文件夹 / 整理 · 组 / 共用枢轴 · 附加 / 继承运动](./assets/controls.svg)

- 右键选**组 → 解锁**可单独调整成员，完成后锁定。**取消分组**快捷键为 ⇧G（Shift+G），可拆开选中的锁定组。

- 通过**设置 → 允许组选择**或 ⇧⌘G（Ctrl+Shift+G）临时切换组选择，保留成员关系。
