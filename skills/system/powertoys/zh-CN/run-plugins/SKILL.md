---
name: powertoys-run-plugins
title: "调整 PowerToys Run 插件范围与排序"
description: "让专用搜索只响应前缀，并调整混合结果的显示延迟。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerToys Run", "直接激活", "全局结果"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/run"
---

# 调整 PowerToys Run 插件范围与排序

让专用搜索只响应前缀，并调整混合结果的显示延迟。

1. 进入 **PowerToys 设置 > PowerToys Run > 插件**。启用插件并展开设置，查看**直接激活命令**。

2. 开启**包含在全局结果中**后，按 **Alt+Space** 输入内容可同时搜索该插件和其他来源。取消勾选后仅用前缀调用。

3. 输入 `@ color` 限定 PowerToys 结果，用 `!!` 加曾选结果的片段搜索历史。按 **Esc** 隐藏启动器。

![全局搜索 — Alt + Space → 直接激活 — @ color → 历史记录 — !! + 片段](./assets/diagram.svg)

4. 自定义前缀时避开路径和表达式的起始字符。将 `(` 分给插件会截获以括号开头的计算。

5. **输入平滑**可分别延迟即时插件和后台插件。提高已选项目权重可加快常用结果上移，设为零则禁用加权。
