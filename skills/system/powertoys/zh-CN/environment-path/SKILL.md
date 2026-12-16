---
name: powertoys-environment-path
title: "编辑 Windows Path 并合并重复目录"
description: "选择变量范围，识别等价目录并保留查找顺序。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["环境变量", "Path", "删除重复项"]
sources:
  - title: "环境变量 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/environment-variables"
---

# 编辑 Windows Path 并合并重复目录

选择变量范围，识别等价目录并保留查找顺序。

1. 进入 **PowerToys 设置 > 环境变量**。修改系统变量时启用**以管理员身份打开**。普通权限可编辑用户或配置文件变量。

2. 打开编辑器，在目标范围找到 **Path**，选择 **… > 编辑** 查看各目录条目。

3. 选**删除重复项**。比较时忽略大小写、斜杠方向和末尾分隔符，并展开环境变量引用。

![变量引用 — %SystemRoot% → 展开示例 — C:\Windows → 保留 — 首次出现的条目](./assets/diagram.svg)

4. 当 `%SystemRoot%` 展开为 `C:\Windows` 时，两者表示同一目录。保留首次出现的写法，其余条目的相对顺序不变。

5. 保存后查看**已应用变量**顶部计算出的 Path。活动配置文件还可能提供刚才编辑的列表以外的值。
