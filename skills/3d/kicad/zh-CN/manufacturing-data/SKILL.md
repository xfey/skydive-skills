---
name: kicad-manufacturing-data
title: "IPC-2581 与 ODB++ 制造数据"
description: "用结构化交换格式打包制板与装配信息。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "IPC-2581", "ODB++", "BOM 映射", "制造输出"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · IPC-2581 文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#ipc-2581-export"
  - title: "KiCad 9.0 · PCB 编辑器 · ODB++ 文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#odb-export"
---

# IPC-2581 与 ODB++ 制造数据

在**文件 → 制造输出**中按接收方 CAM 系统选择 IPC-2581 或 ODB++。两者都携带层、钻孔和定位数据。

- **IPC-2581** 写出 XML。选择 B 或 C 版本、单位及小数精度。可用 ZIP 压缩 XML 以便传输。

- **BOM 映射**将内部标识、制造商和料号列关联到封装字段。映射前先从原理图更新电路板字段。

![制造数据、字段映射、交换数据包](./assets/controls.svg)

- KiCad 9 的 **ODB++** 生成目录式数据库。按导入器要求选择未压缩文件夹、ZIP 或 TGZ。

- **精度**按所选单位的小数位数计算。传递未压缩的 ODB++ 输出时保留完整目录树。
