---
name: after-effects-model-shadow-catcher
title: "高级 3D：环境光与阴影捕手"
description: "为导入模型设置 HDR 环境光，让接影平面只在二维背景上显示阴影。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["GLB", "环境光", "HDRI", "阴影捕手", "高级 3D"]
sources:
  - title: "将 3D 模型导入并添加到合成中"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/import-files/import-and-add-3d-models/import-3d-model.html"
  - title: "在 3D 场景中创建逼真的反射和环境光照"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/create-realistic-reflections-and-ambient-lighting/image-based-lighting.html"
  - title: "阴影捕手"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/cast-and-accept-shadows/shadow-catchers.html"
---

# 高级 3D：环境光与阴影捕手

阴影捕手通过 **接受阴影 > 仅** 显示投影，让接收表面自身保持透明。

1. 按 **Cmd+I**（Windows **Ctrl+I**）导入 `.glb`、HDR 全景图和背景素材。模型放在二维背景上方，确认 **合成设置 > 3D 渲染器 > 高级 3D**。

2. 加入 HDR 图层。选 `图层 > 新建 > 光照`，类型选 **环境**。在 **光照选项 > 源** 指定 HDR 层，关闭源图层可见性。

![高级 3D、HDR 环境、地面平面、仅阴影](./assets/diagram.svg)

3. 打开环境光和模型的 **投射阴影**，绕 Y 轴转动光源，使亮面方向与实拍一致。

4. 在模型和背景间加纯色层。开启三维，X 轴旋转 **90°**，放大铺开。切到侧视图，移动平面直到与模型底部相接。

5. 选地面连按 **AA**。关闭 **投射阴影**，把 **接受阴影** 设为 **仅**。阴影突然截断时，扩大地面直至能容纳整条投影。
