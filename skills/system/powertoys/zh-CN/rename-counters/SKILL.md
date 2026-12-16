---
name: powertoys-rename-counters
title: "控制 PowerRename 编号与大小写"
description: "独立设置编号位数、起点、步长与字母大小写。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerRename", "枚举项目", "文本格式"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/powerrename"
---

# 控制 PowerRename 编号与大小写

独立设置编号位数、起点、步长与字母大小写。

1. 在资源管理器中右键选中的文件，选**使用 PowerRename 重命名**。选**仅文件名**并开启**使用正则表达式**。

2. 搜索 `^.+$` 匹配整个文件主名。打开**枚举项目**，在**替换为**中输入 `Item_${}`，从零开始计数。

3. 输入 `Item_${padding=4;increment=2;start=10}`，从 10 开始，每个重命名项递增 2，补零至四位。

![起点 — 0010 → 步长 +2 — 0012 → 四位编号 — 0014](./assets/diagram.svg)

4. 在**文本格式**中选择小写、大写、首字母大写或每个单词首字母大写。**区分大小写**只影响匹配。

5. 应用前查看首尾入选行。若需随机标识符，可切换到随机值模式并用 `${ruuidv4}` 替代顺序编号。
