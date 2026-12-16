---
name: figma-token-json
title: "Tokens Studio 变量导入与 JSON 视图"
description: "将 Figma 集合与模式映射为插件令牌集，按集提取 JSON 并保留引用关系。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [Tokens Studio, 设计令牌, JSON, 变量导出]
sources:
  - title: "Import Variables from Figma | Tokens Studio for Figma"
    url: "https://docs.tokens.studio/figma/import/variables/"
  - title: "JSON View | Tokens Studio for Figma"
    url: "https://docs.tokens.studio/manage-tokens/token-sets/json-view"
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
---

# Tokens Studio 变量导入与 JSON 视图

在变量源文件中操作。插件会根据集合和模式拆分令牌集，每个模式对应一份数据。

- 在快捷操作 **Cmd+K**（Windows **Ctrl+K**）的 Plugins 中搜 **Tokens Studio for Figma**。文件尚无插件数据时选 **New empty file**。

- 打开 **Tokens → Styles & Variables → Import Variables**。含无单位计数时关掉 **Convert numbers to dimensions**。全是尺寸时可开启转换，关闭 **Use rem for dimension values** 以保留像素。

- 点 **Import** 预览差异。**New Tokens** 中的 **Create all** 只建新令牌，**Existing Tokens** 中的 **Update all** 只更新已关联值。

![一个集合拆成两套令牌，分别保存为两个 JSON 文件](./assets/token-json.svg)

- 选令牌集，将 **Token View** 切到 **JSON**。点入编辑器，按 **Cmd+A**（Windows **Ctrl+A**）全选，再用 **Cmd+C**（Windows **Ctrl+C**）复制。

- 每套令牌单独存为 JSON 文件。别名引用的基础令牌集也需一起保存，供下游工具解析。
