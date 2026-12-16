---
name: powertoys-hosts-editor
title: "筛选和切换主机文件编辑器条目"
description: "关联主机名和地址，处理环回重复项并保留会话备份。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["主机文件编辑器", "活动条目", "主机文件备份"]
sources:
  - title: "主机文件编辑器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/hosts-file-editor"
---

# 筛选和切换主机文件编辑器条目

关联主机名和地址，处理环回重复项并保留会话备份。

1. 从 **PowerToys 设置 > 主机文件编辑器** 打开编辑器。启用**以管理员身份打开**可编辑，否则为只读。

2. 选**新建条目**，输入 IP 地址、主机名和可选注释。开启**活动**并选**添加**。关闭活动可保留映射但暂停使用。

3. 单击筛选图标，按**地址**、**主机**或**注释**缩小结果。更改映射前可查看同名的其他匹配条目。

![条目 — 地址与主机名 → 筛选 — 名称或注释 → 备份 — 会话首次保存](./assets/diagram.svg)

4. **将环回地址视为重复项**会把同一主机的 `127.0.0.1` 与 `::1` 视为重复。位置与编码选项控制条目的写入方式。

5. 开启备份后，每次会话首次保存默认在 `%SystemRoot%\System32\drivers\etc` 创建副本。可按数量或按保留天数与数量自动清理。
