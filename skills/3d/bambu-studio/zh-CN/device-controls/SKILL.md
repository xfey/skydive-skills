---
name: bambu-studio-device-controls
title: "设备状态、速度档位与温度调整"
description: "读取实时温度及 AMS 状态，切换当前任务速度档。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["设备", "选择打印机", "设备状态", "控制", "AMS", "静音"]
sources:
  - title: "Bambu Lab Wiki · 远程控制和监控打印机"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/remote-control"
  - title: "BambuStudio · StatusPanel.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/StatusPanel.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 设备状态、速度档位与温度调整

**设备 → 选择打印机 → 设备状态**。当前任务显示进度与剩余时间。使用**控制**面板前先核对设备名称。

- 查看 **AMS** 各槽颜色、材料类型及当前送料状态。只看预览中的项目颜色无法判断实际装入的料卷。

- 打印中打开速度控件。**静音**降速，**标准**恢复基准，支持时可选**运动**或**狂暴**提高速度。

![目标与实测 / 速度 · 运行中切换](./assets/controls.svg)

- 档位影响当前任务。需要长期或分区域限速时改**工艺 → 速度**再切片。提速也会提高体积流量需求。

- 区分喷嘴和热床的实测与目标温度。编辑可用目标值并确认。后续 G-code 指令可能覆盖实时设定。
