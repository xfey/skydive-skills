---
name: davinci-resolve-fairlight-mix-minus
title: "FlexBus 全混与国际声双立体声总线路由"
description: "让对白绕过音乐音效总线，将全混和无对白版本映射到同一母版的两条立体声音轨。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Fairlight, 灵活总线, M&E, 国际声, 多音轨交付]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 17 Fairlight 音频指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-17-Fairlight-Audio-Post.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Fairlight Audio Post（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fairlight-Audio-Post.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 171 · Busses and Patching"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# FlexBus 全混与国际声双立体声总线路由

国际声总线排除对白及其混响返回。各轨仅经一条分组总线送到主输出，使 **DX + ME** 只相加一次。

1. 在灵活总线项目中按 **Shift+7**，打开 `Fairlight > 总线格式`，将立体声主总线命名为 **FULL**。点两次 `添加总线`，新增两条立体声总线 **DX** 和 **ME**。
2. 在 `调音台 > 总线输出` 点对白轨的 **+** 选 DX，音乐、音效轨选 ME。点击各轨原有 FULL 分配块的右侧并移除该总线输出，避免信号重复送到 FULL。
3. 把 DX 和 ME 的输出都指定为 FULL。在 `控制室监听` 中单听 ME 的对白段落，再切回 FULL。若听到人声尾音，把对白混响返回轨改送 DX。

![DX 与 ME 分别送至 FULL，对白不进入 ME](./assets/bus.svg)

4. 按 **Shift+8** 到 `交付`，选 `单个片段`、**QuickTime** 和兼容的视频编码。在 `音频` 中选 `线性 PCM`、**24 位**，`输出轨道 1` 选 **FULL（立体声）**。
5. 点输出轨道 1 旁的 **+**，轨道 2 选 **ME（立体声）**。关闭每个声道单独渲染一条轨道的选项，保留两对立体声，添加到渲染队列。

![QuickTime 母版中独立的两对立体声](./assets/tracks.svg)
