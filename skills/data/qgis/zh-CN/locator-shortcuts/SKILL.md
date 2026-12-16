---
name: qgis-locator-shortcuts
title: "搜索栏前缀与自定义键盘快捷键"
description: "用前缀限定命令、图层或算法搜索范围，给常用操作分配快捷键。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["搜索", "键盘快捷键", "操作", "处理算法"]
sources:
  - title: "QGIS 3.44 · QGIS 界面"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/qgis_gui.html#locator-bar"
  - title: "QGIS 3.44 · QGIS 配置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/qgis_configuration.html#keyboard-shortcuts"
---

# 搜索栏前缀与自定义键盘快捷键

状态栏左端的搜索框根据第一个词决定搜索范围。

1. 按 **⌘K**（**Ctrl+K**），输入前缀和一个空格。搜索框为空时双击菜单中的过滤项可插入当前前缀。

2. 用 `.` 搜操作、`l` 搜工程图层、`a` 搜数据处理算法。例如 `. 过滤` 搜命令名，`a 缓冲区` 搜工具箱。

![搜索范围](./assets/controls.svg)

3. 在当前图层中用 `f @field text` 查值，把 `field` 换成实际列名。按 **Tab** 补全字段。通过放大镜菜单进入 **搜索** 设置可改前缀。

4. 在 **设置 → 键盘快捷键** 中按操作名过滤，点 **更改** 后按组合键。**设为空** 可解除绑定，**设为默认** 恢复原键位。
