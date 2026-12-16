---
name: kicad-viewer-raytracing
title: "光线追踪、模型可见性与图像导出"
description: "用真实感着色渲染视图并控制可见器件。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["3D 查看器", "光线追踪", "3D 模型", "DNP", "PNG"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 用 3D 查看器生成图像"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#用_3d_查看器生成图像"
  - title: "KiCad 9.0 · PCB 编辑器 · 3D 查看器控制"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#3d_查看器控制"
  - title: "KiCad 9.0 · PCB 编辑器 · 外观管理器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#appearance_manager"
---

# 光线追踪、模型可见性与图像导出

从 PCB 编辑器打开**视图 → 3D 查看器**。先在交互渲染中构图，再启用**设置 → 光线追踪**。

- **外观**控制包括 DNP 在内的模型类别。单个器件缺失时检查封装模型路径，整类消失时检查类别开关。

- 用**色块**修改阻焊与板材外观。保存预设后可再次调用相同的层和模型可见性。

![层可见性、光线追踪、导出图像](./assets/controls.svg)

- **光线追踪**计算光照和阴影，比交互显示耗时。此模式下不显示栅格线与选择高亮。

- 通过**文件**菜单将当前视图导出为 **PNG**，也可导出 JPG 或复制到剪贴板。需要实体几何时使用 PCB 编辑器的 STEP 导出功能。
