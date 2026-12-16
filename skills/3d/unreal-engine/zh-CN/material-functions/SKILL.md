---
name: unreal-engine-material-functions
title: "复用材质函数与全局参数集合"
description: "通过函数引脚复用图表逻辑，用集合跨材质同步数值。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Material Function", "CollectionParameter", "MPC"]
sources:
  - title: "Epic Games · 在虚幻引擎中创建和使用材质函数"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-and-using-material-functions-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎中的材质参数集合"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-material-parameter-collections-in-unreal-engine?application_version=5.6"
---

# 复用材质函数与全局参数集合

**内容浏览器 → 添加 → 材质 → 材质函数或材质参数集合**

通过函数引脚复用图表逻辑，用集合跨材质同步数值。

- 函数内将 **FunctionInput** 经表达式连接到 **FunctionOutput**。命名引脚，确保输入类型匹配调用端。

- 设置预览值，启用**使用预览值作为默认值**让输入可选。将函数资产拖入材质即可调用。

- 应用函数更改会更新依赖材质。若删除调用端正在使用的输出，相关图表可能断线。

![函数 / 输入到输出 · 集合 / 共享值 · 材质 / 多处读取](./assets/controls.svg)

- 在**材质参数集合**中添加命名标量或矢量参数。各图表添加 **CollectionParameter**，选择集合与参数名称。

- 蓝图使用集合版**设置标量参数值**或**设置矢量参数值**。当前世界全部读取者同步更新，单对象数值用动态材质实例。
