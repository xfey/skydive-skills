---
name: qgis-style-transfer
title: "命名图层样式、QML 文件与样式传递"
description: "复制指定样式类别，将可复用图层配置保存到工程外。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层样式", "QML", "复制样式", "样式管理器"]
sources:
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#managing-custom-styles"
  - title: "QGIS 3.44 · 样式管理器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/style_manager.html"
---

# 命名图层样式、QML 文件与样式传递

图层样式除符号外还可含标注、字段与表单。命名样式先归属单个图层，再按需传递。

1. 在 **图层** 面板右键源图层，选 **样式 → 复制样式** 并指定类别。在兼容目标层用 **样式 → 粘贴样式**。只复制符号系统即可保留目标表单。

2. 同一图层要保留多套配置时，打开 **图层属性 → 样式**，在改渲染器前增加命名样式。切换名称即可调用各套配置。

![三种样式复用范围](./assets/controls.svg)

3. 用 **样式 → 保存样式**，选 **QGIS图层样式文件** 生成 `.qml`，在保存窗口选择类别。文件保存配置，几何仍在原数据源。

4. 在兼容图层选 **加载样式**。表达式仍引用原字段名。复用单个符号和色带时用 **设置 → 样式管理器**。
