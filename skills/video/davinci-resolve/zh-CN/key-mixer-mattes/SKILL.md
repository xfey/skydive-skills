---
name: davinci-resolve-key-mixer-mattes
title: "键混合器的遮罩并集、相减与交集"
description: "组合多路独立的蓝色键输出，用结果限制单个 RGB 校正节点。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["键混合器", "键输入", "限定器", "蒙版", "反转"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3356–3362"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3356"
---

# 键混合器的遮罩并集、相减与交集

键混合器组合遮罩，输出决定下游校正器的生效范围。主图像通过独立的绿色连线传递。

1. 按 **Shift+6** 到调色页，右键点击节点区空白处 → `添加节点 > 键混合器`。同一绿色图像源接两个校正器 A 和 B，各用限定器或窗口生成键。

2. A、B 的蓝色输出分别接混合器输入 1、2。混合器蓝色输出接目标校正器的蓝色输入。目标校正器保留在 RGB 主路径中。

3. 双击混合器，打开 `键` 面板。各输入连线默认相加，每路均可单独调节增益和偏移。

![默认并集、蒙版反转相减与蒙版交集](./assets/diagram.svg)

4. 对输入连线 2 只开启键输入蒙版（Matte）可保留交集。再打开反转（Invert）即可从 A 扣除 B。

5. 要从 B 扣除 A，先恢复输入 2，再对输入 1 开启这两个开关。选接收校正器，开启 `突出显示黑白` 查看组合键。
