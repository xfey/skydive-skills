---
name: logic-pro-track-import
title: "轨道导入栏与总线重新分配"
description: "在项目间迁移混音设置、片段或自动化并处理总线编号冲突。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["轨道导入", "保留总线编号", "路由"]
sources:
  - title: "Apple · Logic Pro · 从其他项目中导入数据和设置"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce085447/mac"
  - title: "Apple · Logic Pro · 管理项目资源"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce0d70e7/mac"
---

# 轨道导入栏与总线重新分配

每行表示源项目的一条轨道或通道条，每个复选框只传输一类数据。

1. 选 `文件 > 导入 > Logic 项目`，选择来源并点按“导入”。所有文件浏览器显示轨道导入视图。按住 Control 点按表头可显示隐藏栏。

2. “内容”导入片段与文件夹，“单元格”导入实时循环乐段。“自动化”单独导入轨道自动化。按 **→** 全选该行，按 **←** 清空。

3. “插件”包含软件乐器与效果设置。“I/O”只传输输入和输出分配。“发送”还会带入目的通道条。

![导入目的位置](./assets/diagram.svg)

4. 若编号已占用，取消勾选“保留总线编号”，让 Logic 为导入的总线分配空闲编号。

5. “添加”（**⌘↓**）在所选轨道下插入轨道。“替换”只适用于单个来源行，会替换目标轨道上勾选的数据。
