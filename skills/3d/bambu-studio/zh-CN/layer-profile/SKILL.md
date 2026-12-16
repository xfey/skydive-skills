---
name: bambu-studio-layer-profile
title: "层高与挤出线宽"
description: "区分垂直分层精度与各种走线的横向宽度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "层高", "首层层高", "线宽", "默认", "首层"]
sources:
  - title: "Bambu Lab Wiki · 层高设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/layer-height"
  - title: "Bambu Lab Wiki · 线宽设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/line-width"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 层高与挤出线宽

**准备 → 工艺 → 质量 → 层高**以毫米设常规 Z 增量。选当前喷嘴预设允许的范围。

- 固定 0.20 mm 时，10 mm 约需 50 层。层高减半，层数约翻倍，缓坡台阶会变细。

- **首层层高**独立控制第一层。上层较细时仍可用较厚首层容纳轻微板面起伏。

![0.20 mm · Z / 0.40 mm · XY](./assets/controls.svg)

- 在**线宽**下设**默认**值，查看**首层**、**外墙**和**顶面**单独数值。线宽决定沿路径铺下的料线宽度。

- 层高和速度相同时，线越宽所需流量越大。较窄外墙能容纳细节。切片查看薄壁处实际保留的路径。
