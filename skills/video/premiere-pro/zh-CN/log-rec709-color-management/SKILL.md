---
name: premiere-pro-log-rec709-color-management
title: "混剪 Log 与 Rec.709 素材并输出 SDR"
description: "校正源色彩空间标记，只做一次技术转换，用 Lumetri 示波器检查 Rec.709 输出。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Log", "Rec.709", "色彩管理", "输入 LUT", "色调映射"]
sources:
  - title: "在 Premiere 中配置剪辑以进行色彩管理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/color-management-using-clip-modify.html"
  - title: "在 Premiere 中配置序列色彩管理 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/configuring-sequence-color-management.html"
  - title: "Premiere 中的色彩管理和 Lumetri 颜色 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/set-up-color-management/lumetri-enhancements.html"
  - title: "了解 Premiere 中的 Lumetri 示波器 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
---

# 混剪 Log 与 Rec.709 素材并输出 SDR

同场的 S-Log3 灰片和机内 Rec.709 直出片，先统一到交付色彩空间再做风格。

1. 选 Log 剪辑，打开**窗口 > Lumetri 颜色**，在**设置 > 源剪辑**查看**媒体色彩空间**，同时核对拍摄记录里的色域和伽马。
2. 非 RAW 素材识别错误时，用**覆盖媒体色彩空间**指定实拍组合，例如 S-Gamut3.Cine/S-Log3。已正确识别的 Rec.709 保持原样。

![只做一次色彩转换](./assets/transform.svg)

3. 在**序列 > 序列设置 > 颜色**选**宽色域（色调映射）**，将**输出色彩空间**设为 **Rec.709**。受管理的剪辑关闭**保留 RGB**。
4. 使用自动转换时**输入 LUT**留空。若已套用 Log 转 709 技术 LUT，先移除再看色彩管理结果，重复转换会压死阴影、截断天空层次。
5. 打开**窗口 > Lumetri 示波器**查看亮度波形。若有纹理的亮云顶端压成平线，回到该镜头微调**基本校正 > 高光**。

![Log 转换前后的反差](./assets/before-after.png)
