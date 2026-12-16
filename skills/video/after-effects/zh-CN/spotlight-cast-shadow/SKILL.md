---
name: after-effects-spotlight-cast-shadow
title: "经典 3D：光照、投影与阴影接收"
description: "调节聚光照射范围、投影偏移、阴影深度与扩散，设置三维图层的投影和接收开关。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["聚光", "投影", "接受阴影", "经典 3D"]
sources:
  - title: "After Effects 中的摄像机、光和目标点"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "在 After Effects 中使用 3D 图层"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-layers/3d-layers/3d-layers.html"
  - title: "星美男 AE 公开课 • 41 灯光"
    url: "https://www.lookae.com/xmn-ae/"
---

# 经典 3D：光照、投影与阴影接收

产生阴影需要开启投影的光源、投影的三维图层和接收阴影的三维表面。图层间距与入射角决定投影偏移。

1. 在 **经典 3D** 中开启两层的三维开关。将接收层放在光线穿过投影层后的方向。例如正面照明时，投影层 Z 为 **0**，接收层 Z 为 **150**。

2. 选 `图层 > 新建 > 光照`，将 **光照类型** 设为 **聚光**，勾选 **投影**。先试 **锥形角度 90°、锥形羽化 50%**。

![投影的三个环节、光源、投影层、接收层](./assets/diagram.svg)

3. 在 **顶部** 和 **前面** 视图让光源偏离中心轴，**目标点** 对准投影层。增大 **锥形角度** 扩大照射范围，增加 **锥形羽化** 柔化光斑边缘。

4. 选投影层连按 **AA**，在 **素材选项** 开启 **投影**。接收层开启 **接受阴影** 和 **接受光照**。夹在两者之间的二维层可能隔开三维组。

5. 在 **光照选项** 试 **阴影深度 40–70%、阴影扩散 5–30 像素**。阴影扩散独立控制投影边缘的虚实，与锥形羽化分开调节。
