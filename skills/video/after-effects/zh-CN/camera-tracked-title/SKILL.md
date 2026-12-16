---
name: after-effects-camera-tracked-title
title: "3D 摄像机跟踪器：解算、平面选取与父级吸附"
description: "筛选跟踪点，确定目标平面，将三维图层对齐跟踪空对象。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [3D 摄像机跟踪器, 摄像机反求, 空对象, 父级和链接, 三维合成]
sources:
  - title: "在 After Effects 中跟踪 3D 摄像机运动"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-3d-composition/3d-camera-tracker-effect/tracking-3d-camera-movement.html"
  - title: "在 After Effects 中调整图层属性"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
---

# 3D 摄像机跟踪器：解算、平面选取与父级吸附

摄像机解算依赖静止细节。摄像机平移形成的视差可提供深度信息，固定机位摇摄缺少这类线索。

1. 选中尺寸与合成一致且未做变换的素材层，在 `窗口 > 跟踪器` 中点 **跟踪摄像机**。分析和解算结束后，在 **效果控件** 中选中 **3D 摄像机跟踪器** 显示跟踪点。

2. 选中独立运动物体上的点，按 **Delete** 删除。待解算更新后，将鼠标悬停在三个相距较远的共面点之间。红色靶心表示平面朝向，拖动中心设置附着位置。

![三个共面点确定目标平面](./assets/plane.svg)

3. 按住 **Control** 单击靶心（Windows **右击**），选 **创建空白和摄像机**。当前解算已有摄像机时选 **创建空白**。空对象继承目标平面的位置与方向。

4. 开启待附着层的 **3D 图层** 开关。按住 **Shift** 将 **父级和链接** 关联器拖到解算出的空对象上，使子层吸附到父级。直接拖动可保留原有偏移。摄像机保持独立。

5. 在 **活动摄像机** 中按 **P、S** 调节局部位置和缩放。局部 **Z = 0** 时锚点落在跟踪平面上。图层滑动时先检查各点是否共面，剔除运动点再解算。

![解算摄像机独立取景，三维子层在空对象局部 Z = 0 处吸附](./assets/parent.svg)
