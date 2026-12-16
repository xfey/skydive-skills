---
name: obs-studio-color-correction-lut
title: "色彩校正与 LUT 强度"
description: "安排 SDR 明暗调整与查找表的顺序，控制变换颜色与输入的混合量。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["色彩校正", "应用 LUT", "量"]
sources:
  - title: "Color Correction Filter"
    url: "https://obsproject.com/zh-cn/kb/color-correction-filter"
  - title: "Apply LUT Filter"
    url: "https://obsproject.com/zh-cn/kb/apply-lut-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# 色彩校正与 LUT 强度

源效果按顺序处理画面。先校正再送入非线性查找表，与先查表再校正通常结果不同。

1. 右击 SDR 源打开`滤镜`。在`效果滤镜`中添加`色彩校正`。需要先统一输入时，把它放在 LUT 上方。

2. `亮度`整体偏移电平，`对比度`改变明暗差距，`伽玛`重新分配中间调。查表前保留高光细节。

3. `饱和度`改变色彩浓度，`色调偏移`旋转色相。`不透明度`则控制下层画面透出多少。

![原始色块与映射色块按 0、0.5 和 1 三档强度混合](./assets/diagram.svg)

4. 添加`应用 LUT`，在`路径`选择兼容的 .cube 或按查找表排列的 PNG。输入色彩空间应匹配查找表，普通照片不能充当查找网格。

5. `量`范围为 0 到 1。0 保留输入，1 完全应用映射，0.5 等量混合两者。若需最后微调，把校正移到 LUT 下方。
