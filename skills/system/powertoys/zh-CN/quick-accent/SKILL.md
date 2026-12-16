---
name: powertoys-quick-accent
title: "调整快速重音的触发键与字符集"
description: "调整重音选择器的弹出延迟，并缩小候选字符范围。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["快速重音", "激活键", "字符集"]
sources:
  - title: "快速重音 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/quick-accent"
---

# 调整快速重音的触发键与字符集

调整重音选择器的弹出延迟，并缩小候选字符范围。

1. 在 **PowerToys 设置 > 快速重音 > 激活键** 选择左右方向键、空格键或两者。先按住基础字母，再按触发键。

2. 此模式下设置**输入延迟（毫秒）**，默认 300，最低 100。用方向键或**空格键**轮换，松键插入。

3. 选择**按住字母**时先输入原字母。默认按住 500 毫秒后弹出选择器，持续时间可设为 100–3000 毫秒。

![基础字母 — 按住 A → 触发键 — 空格键 → 选择 — à · á · â](./assets/diagram.svg)

4. 在**字符**中选语言与符号集。搜索字符可定位所属集合，悬停可查看 Unicode 名称。

5. 启用按频率排序可优先显示常用项。在**排除的应用**中每行填一个进程名，或禁止游戏模式下激活。
