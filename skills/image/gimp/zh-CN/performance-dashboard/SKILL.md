---
name: gimp-performance-dashboard
title: "仪表盘的缓存、交换与性能日志"
description: "对照平铺缓存压力和磁盘交换活动定位渲染延迟。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["仪表盘", "平铺缓存", "交换", "性能日志", "工作区"]
sources:
  - title: "GIMP 3.0 — Dashboard"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-dashboard-dialog.html"
  - title: "GIMP 3.0 — System Resources"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-prefs-system-resources.html"
---

# 仪表盘的缓存、交换与性能日志

仪表盘记录 GIMP 资源随时间的变化。处理器活动和交换活动反映不同的性能限制。

`窗口 > 可停靠对话框 > 仪表盘`

1. 展开缓存、交换、CPU 和内存组。在标签页菜单显示默认隐藏的组。
2. 短暂停顿用较短更新间隔，完整观察长操作则延长历史记录时间。
3. 重置累计统计，重复操作，对照缓存占用与交换读写。交换文件大不等于磁盘正在频繁读写。

![活动量 · 缓存上限 · 历史记录](./assets/diagram.svg)

4. 满缓存伴随反复读写时，在首选项的系统资源中查看**平铺缓存大小**。给系统和其他进程预留内存。
5. 开始记录性能日志，在耗时操作前添加命名标记，操作结束再停止记录。
