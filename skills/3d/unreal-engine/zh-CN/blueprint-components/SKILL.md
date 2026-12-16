---
name: unreal-engine-blueprint-components
title: "蓝图组件层级与图表执行时机"
description: "区分组件默认值、构造时更新与运行时事件。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Blueprint Editor", "Components", "Construction Script", "Event Graph"]
sources:
  - title: "Epic Games · 虚幻引擎中的蓝图类"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-class-assets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的基本组件"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/basic-components-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎蓝图变量"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-variables-in-unreal-engine?application_version=5.6"
---

# 蓝图组件层级与图表执行时机

**内容浏览器 → 添加 → 蓝图类 → Actor → 组件 → 添加**

区分组件默认值、构造时更新与运行时事件。

- 添加场景组件，把各行拖到目标父级。根组件决定Actor变换。子级位置、旋转与缩放通常相对父级。

- 在**视口**选择组件并变换，或在细节中编辑默认值。将组件行拖入图表可创建引用。

- 用**构造脚本**按可编辑属性重复设置对象。编辑器中移动实例或修改属性都可能重新执行脚本。

![组件 / 父级 · 构造 / 重建 · 开始运行 / 运行时](./assets/controls.svg)

- **事件图表**用 Event BeginPlay 开始运行时操作。白色执行线决定顺序，彩色引脚传递指定类型的数据，纯节点按需求值。

- 从引脚拖出并启用**情境关联**列出兼容操作。双击连线添加重走线节点，⌥+单击（Alt+单击）引脚断开连接。
