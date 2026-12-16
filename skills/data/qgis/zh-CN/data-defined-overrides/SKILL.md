---
name: qgis-data-defined-overrides
title: "大小、颜色与旋转的数据定义重设"
description: "用字段或表达式控制属性，并把符号大小映射到限定区间。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据定义重设", "助理", "大小", "scale_linear", "旋转"]
sources:
  - title: "QGIS 3.44 · 符号选择器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/symbol_selector.html#configuring-a-symbol"
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#data-defined-override-setup"
---

# 大小、颜色与旋转的数据定义重设

属性旁的重设按钮为每个要素计算绑定值，同时保留基础设置。

1. 按 **F7** 进入 **符号系统**，点标记符号，打开 **大小** 旁的 **数据定义重设**。字段数值与符号单位匹配时可直接选数值字段。

2. 用 **助理** 设置输入范围和输出大小。毫米保持纸面尺寸，地图单位使屏幕上的标记大小随缩放改变。

![标记直径的线性映射](./assets/controls.svg)

3. 直径需在 2–8 毫米间变化时，选 **编辑** 输入 `scale_linear(coalesce("value",0),0,100,2,8)`。区间外取端点值，NULL 对应 2。

4. 旋转可另绑角度字段，颜色可用 `color_rgb(40,150,95)` 返回。停用绑定即可恢复基础属性并保留表达式。
