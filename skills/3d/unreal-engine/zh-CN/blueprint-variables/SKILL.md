---
name: unreal-engine-blueprint-variables
title: "蓝图默认值、实例编辑与生成引脚"
description: "选择变量的初值来源与覆盖方式。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Instance Editable", "Expose on Spawn", "Class Defaults"]
sources:
  - title: "Epic Games · 虚幻引擎蓝图变量"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/blueprint-variables-in-unreal-engine?application_version=5.6"
---

# 蓝图默认值、实例编辑与生成引脚

**蓝图编辑器 → 我的蓝图 → 变量 → + → 细节**

选择变量的初值来源与覆盖方式。

- 选择变量类型和容器。对象引用保存实例，类引用选择待生成类。编译后可编辑默认值。

- 拖变量到图表时按 **⌘（Ctrl）** 获取，按 **⌥（Alt）** 设置。设置节点在执行输入触发时写入。

- 勾选**可编辑实例（Instance Editable）**或打开变量旁的眼睛图标。编译后选择已放置Actor，在细节中覆盖该字段。

![默认值 / 类 · 覆盖 / 实例 · 生成 / 输入引脚](./assets/controls.svg)

- 同时勾选**生成时公开**。编译，在 Spawn Actor from Class 选择具体类。若缺少新输入，刷新节点。

- 生成引脚输入可在构造时使用。未修改的值来自类默认值。点击已放置实例上的重置箭头恢复继承。
