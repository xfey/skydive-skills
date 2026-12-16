---
name: cinema-4d-redshift-shadow-catcher
title: "遮罩覆写、阴影捕捉与 Alpha"
description: "保留接收面的接触阴影，分别控制其相机可见性与反射表现。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["阴影捕捉器", "Redshift", "接收面", "遮罩", "阴影"]
sources:
  - title: "Redshift · Matte Options"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Matte+Options.html"
  - title: "Redshift · Matte Shadow Catcher"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Matte+Shadow+Catcher.html"
  - title: "Redshift · Redshift C4D Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_C4D_Light.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 遮罩覆写、阴影捕捉与 Alpha

保留接收面的接触阴影，分别控制其相机可见性与反射表现。

- 右击接收面，选**渲染标签 → Redshift 对象**，再打开**遮罩**页。开启覆写和遮罩。覆写还可能影响子级，应放在对应分支。

- 显示背景可让环境替代接收面。透明接收面的遮罩 Alpha 设为 0。应用到二次射线可把遮罩扩展到反射、折射与全局照明。

![接收面 (RS 对象) → 遮罩 (启用覆写) → 阴影 (影响 Alpha)](./assets/controls.svg)

- 在**阴影**启用阴影捕捉及影响 Alpha。透明度控制阴影浓度，颜色控制色调。单独查看 Alpha，区分背景图像与阴影覆盖率。

- 独立的 **Matte Shadow Catcher** 着色器可把摄像机投射与阴影合成。使用该着色器时需在相关灯光上开启 Matte Shadow Illuminator。该开关位于灯光的贡献页。
