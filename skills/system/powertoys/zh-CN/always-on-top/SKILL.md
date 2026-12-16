---
name: powertoys-always-on-top
title: "用 Always On Top 固定窗口"
description: "用边框和声音识别置顶状态，按应用或游戏模式限制激活。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["Always On Top", "窗口置顶", "边框"]
sources:
  - title: "Always On Top · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/always-on-top"
---

# 用 Always On Top 固定窗口

用边框和声音识别置顶状态，按应用或游戏模式限制激活。

1. 激活窗口并按 **Win+Ctrl+T**。切换焦点后它仍位于普通窗口上方。再次对该窗口按此键或关闭窗口可取消置顶。

2. 在 **PowerToys 设置 > Always On Top** 启用标题栏上下文菜单选项，即可右键切换置顶。

3. 打开**在固定窗口周围显示边框**，选择 Windows 默认颜色或自定义颜色，再调不透明度、像素粗细和圆角。

![置顶 — Win + Ctrl + T → 状态提示 — 边框与声音 → 例外 — 游戏模式](./assets/diagram.svg)

4. 启用声音后，固定和取消固定都有提示音。游戏模式下禁止激活可避免游戏中误触。

5. 在**排除的应用**中每行填写一个可执行文件名。片段 `Notepad` 也会匹配 Notepad++。其他置顶窗口仍可能遮挡已固定窗口。
