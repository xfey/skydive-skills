---
name: powertoys-environment-profiles
title: "应用与撤回环境变量配置文件"
description: "成组切换环境变量，并判断同名变量的生效优先级。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["环境变量", "配置文件变量", "已应用变量"]
sources:
  - title: "环境变量 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/environment-variables"
---

# 应用与撤回环境变量配置文件

成组切换环境变量，并判断同名变量的生效优先级。

1. 在 **PowerToys 设置 > 环境变量** 打开环境变量编辑器，选**新建配置文件**并命名。

2. 选**添加变量**创建名称和值，或加入现有用户变量、系统变量。关闭**已启用**可只保存而暂不应用。

3. 打开配置文件开关。同一时间只能启用一个。**已应用变量**先列出计算后的 Path，再列出配置文件变量。

![最高优先级 — 配置文件 → 其次 — 用户 → 后备 — 系统](./assets/diagram.svg)

4. 普通变量同名时优先取配置文件值，其次用户值，最后系统值。应用覆盖时 PowerToys 会备份原用户值。

5. 关闭配置文件可恢复已备份的用户值。终端或应用若仍显示旧值，重新打开即可继承新环境。
