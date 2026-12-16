---
name: powertoys-paste-custom
title: "配置高级粘贴的模型提供程序与自定义操作"
description: "选择默认模型，按格式指定其他模型，并预览生成结果。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["高级粘贴", "使用 AI 粘贴", "自定义格式预览"]
sources:
  - title: "高级粘贴 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/advanced-paste"
---

# 配置高级粘贴的模型提供程序与自定义操作

选择默认模型，按格式指定其他模型，并预览生成结果。

1. 打开 **PowerToys 设置 > 高级粘贴 > 使用 AI 粘贴**，启用功能，选择**模型提供程序 > 添加模型**。

2. 选择在线提供程序并填写所需终结点或密钥，也可选择已配置的本地 Ollama。**保存**并设为默认。在线转换会把内容发送给该提供程序。

3. 在**自定义操作**中填写名称、描述和格式提示。模型留空会沿用默认值，也可单独为此操作指定模型。

![模型提供程序 — 本地或在线 → 保存格式 — 操作与热键 → 预览 — 粘贴前查看](./assets/diagram.svg)

4. 选择是否在 **Win+Shift+V** 窗口显示该操作，并按需分配快捷键。隐藏 AI 输入框后仍可使用已保存的操作。

5. 启用**自定义格式预览**可在插入前查看转换结果。**修复拼写和语法 > 辅导模式**可显示各处修改的原因。
