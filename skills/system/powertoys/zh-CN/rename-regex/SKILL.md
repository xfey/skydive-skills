---
name: powertoys-rename-regex
title: "用 PowerRename 正则捕获组重排文件名"
description: "限定匹配边界，按编号引用捕获内容并保留扩展名。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["PowerRename", "正则表达式", "捕获组"]
sources:
  - title: "PowerRename · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/powerrename"
---

# 用 PowerRename 正则捕获组重排文件名

限定匹配边界，按编号引用捕获内容并保留扩展名。

1. 在资源管理器中选择**使用 PowerRename 重命名 > 应用对象 > 仅文件名**。启用**使用正则表达式**及匹配所有项的选项，以便引用捕获组。

2. 在**搜索**中输入 `^([A-Za-z]+)-(\d+)$`。首尾锚点要求整个主名由字母、连字符和数字组成。

3. **替换为**填 `$2_$1`。圆括号从左到右编号，`$1` 保留字母，`$2` 保留全部数字，包括前导零。

![输入 — AB-042.png → 替换为 — $2_$1 → 预览 — 042_AB.png](./assets/diagram.svg)

4. 若匹配完整文件名，用 `\.` 匹配字面句点。未转义的点可以匹配任意单个字符。

5. 在**应用**前查看结果。需要扩展语法时查看 **PowerToys 设置 > PowerRename > 使用 Boost 库**，引擎选择会影响支持的表达式。
