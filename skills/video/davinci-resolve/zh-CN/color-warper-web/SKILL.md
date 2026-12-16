---
name: davinci-resolve-color-warper-web
title: "色彩扭曲器的色相饱和度网格与锁点"
description: "按角度改变色相，沿半径调整饱和度，并锁住邻近色样。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["色彩扭曲器", "色相", "饱和度", "网格"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3142–3148"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3142"
---

# 色彩扭曲器的色相饱和度网格与锁点

**色相与饱和度** 模式采用放射网格。**色度与亮度** 模式用两张矩形网格调整色度与明暗的关系。

1. 按 **Shift+6** 到调色页，打开 `色彩扭曲器` 的色相与饱和度网格。下方设置网格分辨率。分区越少，牵动的颜色越多，分区越密，影响范围越窄。

2. 在检视器悬停，十字线指示样本位置，方框标出最近的网点。按住 **Option**（Windows **Alt**）点击网点预览受影响颜色。

3. 按住 **Shift+Cmd**（Windows **Shift+Ctrl**）点击检视器中的颜色，锁住最近的网点。未锁定的邻点可随调整拉伸。

![锁定色样后分别沿角度和半径调整色相与饱和度](./assets/diagram.svg)

4. 保持半径不变绕圆心拖动可偏移色相。向外拖提高饱和度，向内拖接近中性。避免网格线交叉。

5. 中心点保护中性色，主动拖动才会改变白点。右键点击已修改的网点可解锁并恢复原位。
