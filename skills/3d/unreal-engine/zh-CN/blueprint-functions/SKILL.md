---
name: unreal-engine-blueprint-functions
title: "蓝图函数、宏与折叠图表"
description: "选择可调用的函数、展开的宏或局部嵌套图表。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Blueprint Function", "Macro", "Pure", "Collapse Nodes"]
sources:
  - title: "Epic Games · 虚幻引擎中的函数"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/functions-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的宏"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/macros-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎蓝图可视化脚本编辑器中的图表编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/graph-editor-for-the-blueprints-visual-scripting-editor-in-unreal-engine?application_version=5.6"
---

# 蓝图函数、宏与折叠图表

**蓝图编辑器 → 我的蓝图 → 函数或宏 → +**

选择可调用的函数、展开的宏或局部嵌套图表。

- 已有逻辑可框选相连节点，右键 → **折叠为函数**。跨边界连线变为输入输出，在细节中命名引脚。

- 函数只有一个执行入口，需同步返回。添加指定类型的输出并连接返回节点。延迟等潜在操作应留在支持它们的事件图表中。

- 无副作用的计算可开启**纯**。调用仅有数据引脚，其他使用者可能触发再次求值。高开销结果可用变量缓存。

![函数 / 调用 · 宏 / 出口引脚 · 折叠 / 局部图表](./assets/controls.svg)

- 在**宏**中选中隧道节点并添加执行或数据引脚。多个执行输出可以分支。编译时每个使用点展开一份副本。

- 仅整理布局时选择**折叠节点**。双击进入嵌套图表，或右键 → **展开节点**还原到父图表。
