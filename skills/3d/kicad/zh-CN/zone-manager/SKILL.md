---
name: kicad-zone-manager
title: "填充区优先级、分层预览与网格填充"
description: "处理相交的覆铜区并逐层比较实际填充图案。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "填充区管理器", "优先级", "网格填充", "填充区预览"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 管理填充区"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#managing_zones"
  - title: "KiCad 9.0 · PCB 编辑器 · 使用敷铜"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 8.0 · PCB 编辑器 · 使用敷铜"
    url: "https://docs.kicad.org/8.0/zh/pcbnew/pcbnew.html#working-with-zones"
---

# 填充区优先级、分层预览与网格填充

在 KiCad 9 PCB 编辑器选择**工具 → 填充区管理器**。用上方列表中的名称、网络与层识别各填充区。

- **优先级**从上到下递减。上移填充区可优先填充，其他网络的低优先级覆铜会避开已占用的铜箔。

- 用**层选项卡**分别预览多层填充区。同样的边界会因各层邻近走线与焊盘不同而出现不同空隙。

![边界相交、优先填充、网格填充](./assets/controls.svg)

- **填充类型**可选实心或网格覆铜。设置网格线宽、间隔和角度。外框阴影线只改变编辑器边界显示。

- 单击**更新显示的填充区**刷新预览。确认修改后回到板上按 **B**。8.0 可逐个选中填充区按 **E** 设置优先级。
