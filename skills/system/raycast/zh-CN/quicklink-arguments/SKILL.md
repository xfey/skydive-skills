---
name: raycast-quicklink-arguments
title: "编写 Quicklink 查询模板与控制网址编码"
description: "把输入的参数或选中文字传入网址，避免特殊字符改变查询结构。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Quicklinks", "Query", "percent-encode", "raw", "常用工具"]
sources:
  - title: "Quicklinks · Raycast Manual"
    url: "https://manual.raycast.com/quicklinks"
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
---

# 编写 Quicklink 查询模板与控制网址编码

把输入的参数或选中文字传入网址，避免特殊字符改变查询结构。

1. 打开 **Settings → Quicklinks → Add from Library** 或运行 **Create Quicklink**。名为 Query 的输入框写作 `{argument name="Query"}`。

2. 在 **Link** 填入 `https://duckduckgo.com/?q={argument}`，设置 **Name** 后按 `⌘↩`。示例中的 `{Query}` 是字段简写，模板里应写完整的命名参数。

3. 选中保存的快捷链接，填写参数再按 `↩`。`https://github.com/{argument name="org"}/{argument name="repo"}` 会提供两个输入框。

![Query → 输入 A B · {argument} → 网址参数 A%20B · {argument | raw} → 原样保留 A B](./assets/diagram.svg)

4. Quicklinks 默认对参数值做百分号编码，空格变成 `%20`。显式写法为 `{clipboard | percent-encode}`，避免对同一值重复编码。

5. 例如 `~/Documents/{argument | raw}` 用 `{argument | raw}` 保留子目录分隔符。网址中的原始 `&` 可能会另起一个查询参数。

6. 单参数链接可在 **Settings → Quicklinks** 启用 **Pass Selected Text as Argument** 后用快捷键调用。也可在模板中直接嵌入 `{selection}`。
