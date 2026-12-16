---
name: powertoys-mouse-lock
title: "用鼠标按钮锁定完成长距离拖动"
description: "通过时间与位移阈值区分静止长按和普通拖动。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "鼠标按钮锁定", "拖动阈值"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
---

# 用鼠标按钮锁定完成长距离拖动

通过时间与位移阈值区分静止长按和普通拖动。

1. 启用 **PowerToys 设置 > 鼠标实用工具 > 鼠标按钮锁定**。在按钮和行为中选择允许锁定的按键，初始仅选中右键。

2. 将**按住持续时间**设在 200–2200 毫秒内。按住已启用的按钮并保持鼠标静止达到设定时长，初始值为 1200 毫秒。

3. 松开实体按键后移动指针即可继续拖动。按任意鼠标键结束锁定。

![静止长按 — 1200 毫秒 → 松开 — 继续拖动 → 单击 — 解除锁定](./assets/diagram.svg)

4. 长按时若移动超过**拖动阈值**，会按普通拖动处理。默认 5 像素，可调范围为 0–100 像素。

5. 主键行为重叠时检查 Windows **控制面板 > 鼠标 > 鼠标键 > 启用单击锁定**。对已提升权限的应用操作时，PowerToys 也需提升权限。
