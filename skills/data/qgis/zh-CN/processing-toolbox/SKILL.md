---
name: qgis-processing-toolbox
title: "工具箱输出、原位编辑与历史记录"
description: "选择创建数据集或直接修改活动图层，并从历史记录找回参数。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["新输出", "原位编辑要素", "历史记录", "仅选中的要素"]
sources:
  - title: "QGIS 3.44 · 数据处理工具箱"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing/toolbox.html"
  - title: "QGIS 3.44 · 处理历史记录"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing/history.html"
---

# 工具箱输出、原位编辑与历史记录

多数算法生成独立结果。原位模式只列出与当前图层兼容的编辑操作。

1. 按 **⌘⌥T**（**Ctrl+Alt+T**）打开 **数据处理 → 工具箱**。按算法名搜索，重名时区分提供程序。双击结果打开参数。

2. 指定输入，按需勾选 **仅选中的要素**。从输出菜单选临时图层，或在运行前指定永久文件和表名。

![结果去向](./assets/controls.svg)

3. 直接修改时激活可写矢量层，选中待修改要素，启用 **原位编辑要素**。没有选集时，兼容操作可能作用于整层。

4. 原位修改可在保存图层编辑前撤销。退出原位模式恢复完整列表。按 **⌘⌥H**（**Ctrl+Alt+H**）打开 **数据处理 → 历史记录** 查看先前运行及参数。
