---
name: tableau-packaged-workbook
title: "工作簿链接与便携式 TWBX 包"
description: "打包本地文件和数据提取，并将已发布连接改指本地副本供离线使用。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["TWB", "TWBX", "本地副本", "数据提取"]
sources:
  - title: "Tableau · 打包工作簿"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/save_savework_packagedworkbooks.htm"
  - title: "Tableau · 文件类型和文件夹"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environ_filesandfolders.htm"
  - title: "Tableau · 替换数据源"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/connect_basic_replace.htm"
---

# 工作簿链接与便携式 TWBX 包

`.twb` 保存工作簿定义和连接引用。`.twbx` 把工作簿与支持打包的本地依赖文件放在一起。

1. 实时数据库需要离线使用时，在**数据**窗格右键单击数据源选**提取数据**，保存 `.hyper` 快照并让工作簿使用该快照。

2. 已发布源可在支持时选**创建本地副本**。若副本尚未提取则先提取，再用**数据 → 替换数据源**让工作表指向本地副本，随后关闭不再使用的已发布源。

![TWB · 本地文件 · TWBX](./assets/controls.svg)

3. 选择**文件 → 另存为**，类型选**Tableau 打包工作簿**。本地电子表格、数据提取和相关图片可随工作簿保存。

4. 仍保留的实时连接需要访问对应服务器。包本身是 ZIP 存档，所含数据提取会携带底层记录，且可解包。
