---
name: unreal-engine-material-statistics
title: "材质预览、着色器统计与平台开销"
description: "在指定目标上比较着色器变体，区分编译错误与场景过度绘制。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Material Editor", "Platform Stats", "Shader Complexity"]
sources:
  - title: "Epic Games · 虚幻引擎材质编辑器UI"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/unreal-engine-material-editor-ui?application_version=5.6"
  - title: "Epic Games · 虚幻引擎视图模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# 材质预览、着色器统计与平台开销

**材质编辑器 → 窗口 → 统计数据与平台统计数据**

在指定目标上比较着色器变体，区分编译错误与场景过度绘制。

- 在预览工具栏选择基础体或内容浏览器中选定的网格体。平面适合检查UV，曲面适合查看法线响应。

- 右键中间表达式 → **开始预览节点**隔离该输出。停止预览节点可恢复完整材质。

- 编译后打开**统计数据**。查看着色器指令数、采样器数量及错误。引脚或采样器类型不兼容时定位提示中的表达式。

![预览 / 表达式 · 统计 / 指令 · 平台 / 变体](./assets/controls.svg)

- 在**平台统计数据 → 设置**选目标着色器平台与质量级别。缺少离线编译器可能导致目标无指令统计。

- 更改开关前后比较相同通道与质量级别。关卡中用**着色器复杂度**观察重复像素覆盖，用GPU分析测量耗时。
