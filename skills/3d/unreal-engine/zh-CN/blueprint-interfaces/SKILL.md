---
name: unreal-engine-blueprint-interfaces
title: "蓝图接口签名与消息目标"
description: "通过共享接口向不同蓝图类发送类型明确的请求。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Blueprint Interface", "Implemented Interfaces", "Message"]
sources:
  - title: "Epic Games · 虚幻引擎中的蓝图接口"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-interface-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中实现蓝图接口"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/implementing-blueprint-interfaces-in-unreal-engine?application_version=5.6"
---

# 蓝图接口签名与消息目标

**内容浏览器 → 添加 → 蓝图 → 蓝图接口**

通过共享接口向不同蓝图类发送类型明确的请求。

- 命名函数，在细节中定义输入输出。接口声明签名，具体图表和存储变量放在接收蓝图中。

- 在各接收端打开**类设置 → 已实现的接口 → 添加**，选择接口并编译。

- 无输出签名可在事件图表添加接口事件。带返回值时从我的蓝图 → 接口打开函数，连接返回节点。

![签名 / 类型引脚 · 消息 / 发送 · 目标 / 实现](./assets/controls.svg)

- 从对象引用拖出，选择带信封图标的**消息（Message）**函数。连接目标和必要输入。

- 未实现接口的目标会静默跳过消息。若默认返回值含义不明确，用 **Does Implement Interface** 判断后再分支。
