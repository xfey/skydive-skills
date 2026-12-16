---
name: blender-drivers-custom-properties
title: "自定义属性驱动器与表达式变量"
description: "用一个数值控制多个属性，转换单位并定位数据路径。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["驱动器", "自定义属性", "脚本表达式", "单个属性"]
sources:
  - title: "Blender 4.5 · 自定义属性"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/custom_properties.html"
  - title: "Blender 4.5 · 用法"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/drivers/usage.html"
  - title: "Blender 4.5 · 驱动器面板"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/drivers/drivers_panel.html"
---

# 自定义属性驱动器与表达式变量

驱动器根据输入计算属性值。给源控制项插帧，各目标值即可同步变化。

- 控制物体打开 **物体属性 → 自定义属性 → 新建**，编辑为浮点数，命名 `amount`，范围设 **0…1**。

- 右击数值选 **复制为新驱动器**，再右击目标数值选 **粘贴驱动器**。手动设置可悬停目标按 **Ctrl+D**。

- 在 **编辑驱动器** 中用 **单个属性** 变量 `v`，选源物体，路径填 `["amount"]`。嵌套属性可右击源值 **复制数据路径**。

![属性到旋转的映射](./assets/controls.svg)

- 选 **脚本表达式**。旋转用 `v * pi / 2` 将 0…1 映到 0…90°。界面即使显示角度，驱动器仍以弧度计算。

- 读取求值后的运动时选 **变换通道** 并指定空间。打开 **驱动器编辑器** 检查无效路径或函数曲线映射。让源属性独立于被驱动变换，避免循环依赖。
