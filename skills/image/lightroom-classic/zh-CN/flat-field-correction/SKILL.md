---
name: lightroom-classic-flat-field-correction
title: "平场校正与校准帧"
description: "平场校正从匹配的校准帧测量光照不均与偏色，输出校正后的 DNG。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["平场校正", "校准帧", "DNG"]
sources:
  - title: "平场校正"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/flat-field-correction.html"
  - title: "如何在 Lightroom Classic 中管理文件夹中的照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/photos.html"
---

# 平场校正与校准帧

**图库 > 平场校正**使用透光柔光片拍摄的参考帧，估计光学系统造成的明暗与颜色不均。

1. 同一组保持镜头、光圈、焦距和移轴位置一致。任何一项改变后都应另拍均匀受光的校准帧。

2. 按 **G** 进入网格，按拍摄时间排序。按原有交错顺序同时选中普通照片与对应校准帧，再调用命令。

![同一光学设置 · 平场参考帧 · 校正后 DNG](./assets/controls.svg)

3. 勾选**仅校正偏色**会保留自然光照衰减。取消勾选会同时校正亮度与颜色。**只转换原始文件**排除已渲染文件。

4. 指定 DNG 兼容性与 JPEG 预览大小。不勾选**转换成功后删除原始文件**即可保留源文件，与校正后的 DNG 对照。
