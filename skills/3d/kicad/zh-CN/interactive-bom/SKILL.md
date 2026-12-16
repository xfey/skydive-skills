---
name: kicad-interactive-bom
title: "交互式 HTML 物料清单与封装高亮"
description: "使用可选的 InteractiveHtmlBom 插件生成浏览器可用的交互式装配图。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程管理器", "交互式 BOM", "扩展内容管理器", "InteractiveHtmlBom", "装配"]
sources:
  - title: "KiCad 9.0 · 工程管理器 · 插件和内容管理器"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#plugin-content-manager"
  - title: "KiCad 9.0 · PCB 编辑器 · 操作插件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#操作插件"
  - title: "InteractiveHtmlBom · KiCad 交互式物料清单插件"
    url: "https://github.com/openscopeproject/InteractiveHtmlBom#readme"
---

# 交互式 HTML 物料清单与封装高亮

在 KiCad 工程管理器打开**扩展内容管理器**。搜索 **Interactive HTML BOM**，选择兼容版本并应用挂起的更改。

- PCB 编辑器的**工具 → 外部插件**列出已安装的操作插件。从这里或工具栏图标启动第三方扩展 InteractiveHtmlBom。

- 在**字段**设置中控制显示列和分组。确保电路板包含需要的原理图字段，或选择支持的附加数据源。

![物料行、高亮焊盘、电路板面](./assets/controls.svg)

- 生成独立的 **HTML** 文件。在本地打开并选择正面、背面或双面。选择物料组可定位所有匹配封装。

- 单击图中的封装可**反查**所属物料组。搜索位号，用装配复选框记录进度。
