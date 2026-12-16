---
name: bambu-studio-fuzzy-skin
title: "绒毛表面纹理与尺寸边界"
description: "限制扰动的轮廓范围，控制纹理尺度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "特殊模式", "绒毛表面", "轮廓", "轮廓和孔", "所有墙"]
sources:
  - title: "Bambu Lab Wiki · 绒毛表面"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/fuzzy-skin"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 绒毛表面纹理与尺寸边界

**准备 → 工艺 → 其他 → 特殊模式 → 绒毛表面**在切片时扰动轮廓路径，源网格仍平滑。

- **轮廓**只处理外侧。**轮廓和孔**还影响孔壁，可能使滑动配合变紧。**所有墙**进一步向内生效。

- **绒毛表面点间距**决定扰动点的典型间隔。间距越小变化越密，短移动越多。

![轮廓 / 轮廓和孔](./assets/controls.svg)

- **绒毛表面厚度**控制偏移量。可从线宽的一小部分开始，保留细节和窄间隙。

- 在**对象**中只给目标零件设置效果。在**预览**放大外墙与内孔，对比纹理范围。
