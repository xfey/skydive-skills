---
name: blender-eevee-reflections-shadows
title: "EEVEE 屏幕追踪、反射探头与阴影采样"
description: "区分屏幕追踪缺失和阴影噪波，调整光照探头、厚度与阴影射线数。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["EEVEE Next", "光线追踪", "屏幕追踪", "阴影", "光照探头"]
sources:
  - title: "Blender 4.5 · 光线追踪"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/render_settings/raytracing.html"
  - title: "Blender 4.5 · 采样"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/render_settings/sampling.html"
  - title: "Blender 4.5 · 灯光设置（EEVEE）"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/light_settings.html"
  - title: "Blender 4.5 · 光照探头球体"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/light_probes/sphere.html"
  - title: "Blender 5.0 · 光线追踪"
    url: "https://docs.blender.org/manual/zh-hans/5.0/render/eevee/render_settings/raytracing.html"
---

# EEVEE 屏幕追踪、反射探头与阴影采样

屏幕追踪依赖可见深度。画外信息缺失靠探头补足，阴影颗粒由采样控制。

- 在渲染属性选 **EEVEE**，启用 **光线追踪**，**方法 → 屏幕追踪**，分辨率先用 **1:2**，小细节再对比 **1:1**。

- 画内接触位置缺反射时提高 **屏幕追踪** 精度。射线漏掉薄面就逐步增加 **厚度**，反射拉长或闪烁则回调。

- 画外反射丢失时，在反射区域附近按 **Shift+A → 光照探头 → 球形**，让探头影响范围覆盖反射面。射线离开屏幕后会回退到探头近似值。

![反射数据来源 · 屏幕内命中 · 画面外回退到探头](./assets/setup-trace.svg)

- 在`渲染 → 采样 → 阴影`把 **光线数量** 从 **1** 调到 **4** 比较半影噪波。软阴影有台阶时把步数从 **6** 提到 **10**。

- 大面光漏光时，在灯光数据的 **阴影** 打开 **抖动**。视图预览开启 **抖动阴影**，再用 **F12** 对比最终帧。

- 出现阴影缓冲区已满提示时，增大 **性能 → 内存 → 阴影池**，或调高次要灯光的分辨率限制，降低占用。

![半影采样 · 1 条射线 · 颗粒明显 · 4 条射线 · 更平滑](./assets/result-shadow.svg)
