---
name: powertoys-color-sample
title: "用颜色选取器取色并微调历史颜色"
description: "冻结悬停时会变色的目标，调整样本并导出相关色板。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["颜色选取器", "缩放", "颜色历史记录"]
sources:
  - title: "颜色选取器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/color-picker"
---

# 用颜色选取器取色并微调历史颜色

冻结悬停时会变色的目标，调整样本并导出相关色板。

1. 在 **PowerToys 设置 > 颜色选取器 > 激活行为** 中选择先选取颜色。按 **Win+Shift+C** 启动。

2. 移到目标附近但不要悬停在其上。向上滚动滚轮冻结并放大该区域，再移到冻结画面内选点。

3. 默认左键复制并打开编辑器，中键复制后关闭，右键取消。两种取色动作都会保存颜色。

![取色 — Win + Shift + C → 冻结 — 滚轮向上 → 历史记录 — 最多 20 色](./assets/diagram.svg)

4. 选择色条中心色块可调整 HSV、RGB 或 HEX，再按**选择**。单击色条上下边缘的色块可加入近似色。

5. **打开编辑器**可直接进入最多 20 色的历史记录。右键色块可删除，或选**导出**并按颜色或格式分组。
