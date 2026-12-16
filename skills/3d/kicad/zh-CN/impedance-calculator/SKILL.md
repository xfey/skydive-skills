---
name: kicad-impedance-calculator
title: "传输线阻抗分析与尺寸合成"
description: "依据叠层求阻抗，或从目标阻抗反求走线尺寸。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["计算工具", "传输线", "阻抗", "微带线", "合成"]
sources:
  - title: "KiCad 9.0 · 计算工具 · 传输线"
    url: "https://docs.kicad.org/9.0/zh/pcb_calculator/pcb_calculator.html#transline"
  - title: "KiCad 9.0 · PCB 编辑器 · 配置电路板层叠和物理参数"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-stackup"
---

# 传输线阻抗分析与尺寸合成

打开**计算工具 → 传输线**。按参考平面选用微带线、带状线或耦合微带线模型。

- **基板**参数包括至参考平面的介质厚度、相对介电常数和损耗角正切。按设计输入频率与铜厚。

- **分析**从物理尺寸计算电气参数。其他条件不变时，增大微带线宽度通常降低特性阻抗。

![微带线、带状线、耦合线](./assets/controls.svg)

- **合成**从目标电气参数求选定物理尺寸。输入阻抗，选择未知量，取整后再次分析。

- **耦合线**区分奇模与偶模。对称差分对的差分阻抗为奇模阻抗的两倍。将线宽和间距填入 PCB 网络类。
