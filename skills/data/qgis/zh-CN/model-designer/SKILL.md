---
name: qgis-model-designer
title: "模型构建器的输入、依赖与输出"
description: "用参数和命名输出把数据处理算法连接成可复用模型。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["模型构建器", "模型输入", "依赖", "模型输出", "model3"]
sources:
  - title: "QGIS 3.44 · 模型构建器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing/modeler.html"
---

# 模型构建器的输入、依赖与输出

模型输入成为运行窗口中的控件。算法间连线传递值并决定执行次序。

1. 按 **⌘⌥G**（**Ctrl+Alt+G**）打开 **数据处理 → 模型构建器**。填写模型名和组名，添加矢量输入及关联其单位的距离参数。

2. 添加 **缓冲区**，把图层和距离由固定值改为对应模型输入。将上一算法的输出层作为 **融合** 的输入。

![可复用的数据处理模型](./assets/controls.svg)

3. 将融合结果设为 **模型输出** 并命名。无需单独交付的中间缓冲区留在模型内部。无数据连线但需要指定先后时用 **依赖**。

4. 用 **重排序模型输入** 把相关控件放在运行窗口的相邻位置。表单顺序独立于执行依赖关系。

5. 保存为配置目录下的 `.model3` 供工具箱复用，或将模型存入工程。从工具箱重新打开即可换输入运行。
