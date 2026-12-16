---
name: powertoys-run-values
title: "在 Run 中生成标识符并格式化日期"
description: "选择随机或基于名称的 UUID，转换文本并查询指定时间。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerToys Run", "值生成器", "时间和日期"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/run"
---

# 在 Run 中生成标识符并格式化日期

选择随机或基于名称的 UUID，转换文本并查询指定时间。

1. 在 **PowerToys 设置 > PowerToys Run > 插件** 中启用**值生成器**和**时间和日期**，按 **Alt+Space**。

2. 用 `# guid` 生成随机标识符，`# uuid7` 生成按时间排序的标识符。`# guidv3 ns:DNS example.org` 对相同命名空间和名称给出固定结果。

3. 用 `# base64 abc` 编码，`# base64d YWJj` 解码。使用 `# url` 时，若要保留网址分隔符，只输入待编码的查询片段。

![随机标识符 — # guid → 编码 — # base64 abc → 日历周 — ) calendar week](./assets/diagram.svg)

4. 输入 `)` 浏览日期格式。格式后接 `::` 和本地格式日期，例如美式系统中的 `) calendar week::3/27/2022`。

5. 用 `) unix epoch` 查看当前时间戳。展开日期插件可逐行添加自定义格式。
