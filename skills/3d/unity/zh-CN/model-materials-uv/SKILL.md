---
name: unity-model-materials-uv
title: "FBX 材质重映射与光照贴图 UV 图表"
description: "分离内嵌资源，为烘焙生成有间距且互不重叠的 UV。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资源管理", "FBX", "Extract Materials", "Lightmap UVs", "Pack Margin"]
sources:
  - title: "Unity 6 · 材质 (Materials) 选项卡"
    url: "https://docs.unity3d.com/cn/current/Manual/FBXImporter-Materials.html"
  - title: "Unity 6 · 生成光照贴图 UV (Generate Lightmap UVs)"
    url: "https://docs.unity3d.com/cn/current/Manual/LightingGiUvs-GeneratingLightmappingUVs.html"
---

# FBX 材质重映射与光照贴图 UV 图表

**Project → FBX → Inspector → Materials**

分离内嵌资源，为烘焙生成有间距且互不重叠的 UV。

- 设置 **Material Creation Mode** 导入源材质槽。选 **None** 跳过创建并使用默认材质。

- 对于内嵌材质，**Extract Textures** 提取内嵌图像，**Extract Materials** 生成可编辑的外部材质。

- 在 **Remapped Materials** 为各槽指定已有资源。应用后重新导入仍引用外部材质。

![Embedded 内嵌资源 · Remap 外部材质 · UV2 图表留边](./assets/controls.svg)

- 第二套 UV 不适合烘焙时开启 **Model → Generate Lightmap UVs**。保留手工光照 UV 时关闭。

- 减小 **Hard Angle** 会增加图表接缝。降低 **Angle Error** 与 **Area Error** 可限制畸变，也可能增加碎片。

- 按最低光照贴图分辨率和对象比例计算间隔，或手动调整 **Pack Margin**。应用后烘焙，检查 UV 重叠。
