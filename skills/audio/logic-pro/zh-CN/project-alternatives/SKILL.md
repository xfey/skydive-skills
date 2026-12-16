---
name: logic-pro-project-alternatives
title: "项目备选与存储时的备份"
description: "为整套编配或混音建立项目备选，并恢复指定备选之前存储的版本。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["项目备选", "复原到", "备份"]
sources:
  - title: "Apple · Logic Pro · 使用项目备选和备份"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa158ef77/mac"
  - title: "Apple · Logic Pro · 管理项目资源"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpce0d70e7/mac"
---

# 项目备选与存储时的备份

项目备选共用项目媒体资源，但分别保存轨道布局、路由和插件设置。

1. 存储当前版本。选取 `文件 > 项目备选 > 新建备选`，为副本输入便于识别的名称。

2. 在新备选中修改编配或混音器。片段编辑彼此独立，直接改写共用源文件则可能同时影响两个版本。

3. 通过 `文件 > 项目备选` 中的名称切换，勾号标明当前打开的版本。

![共用项目音频](./assets/diagram.svg)

4. 用同一子菜单的“编辑备选”重新命名或移除条目。长期需要的版本可保留为有名称的备选。

5. 要恢复活跃备选此前的存档，在 `文件 > 复原到` 下选择时间戳。恢复会替换当前内存中的状态。
