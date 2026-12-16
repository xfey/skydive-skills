---
name: qgis-batch-processing
title: "批处理行与自动输出命名"
description: "填充参数列，为各行生成独立输出路径并重载批处理设置。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["输入", "向下填充", "输出", "以批处理方式执行", "自动填充设置"]
sources:
  - title: "QGIS 3.44 · 批处理"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing/batch.html"
  - title: "QGIS 3.44 · 数据处理工具箱"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing/toolbox.html"
---

# 批处理行与自动输出命名

每一行独立执行同一个算法，各列对应参数。

1. 在 **数据处理 → 工具箱** 右键算法选 **以批处理方式执行**。从已加载图层填充输入列，或多选文件建立多行。

2. 在首行设置共用参数，用该列 **自动填充 → 向下填充** 复制。需要不同值时选表达式，从编辑器引用其他列的变量。

![同一算法逐行执行](./assets/controls.svg)

3. 给首行选输出位置。在 **自动填充设置** 中追加顺序号或可区分的输入参数。不同目录的同名输入仍可能产生同名输出。

4. 把批处理参数保存为 JSON 以便重载。输出很多时可在运行前关闭自动加载。后续各行分别读取自己的输入。
