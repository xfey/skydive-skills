---
name: after-effects-mocha-screen-replacement
title: "Mocha AE：平面跟踪与边角定位导出"
description: "分开设置跟踪样条与输出平面，将四角跟踪数据应用到目标层。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: [Mocha AE, 平面跟踪, 平面四角, 边角定位, 透视]
sources:
  - title: "After Effects 中的跟踪和稳定运动工作流程"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "Boris FX • Mocha 2025 User Guide"
    url: "https://borisfx.com/documentation/mocha/12.0.0/"
  - title: "School of Motion • Using Mocha for Tracking and Clean Up in After Effects"
    url: "https://schoolofmotion.com/blog/mocha-tracking-clean-up-after-effects"
---

# Mocha AE：平面跟踪与边角定位导出

X-Spline 样条限定 Mocha 跟踪的像素区域，平面四角决定导出坐标。两者可以使用不同边界。

1. 选素材，执行 `效果 > Boris FX Mocha > Mocha AE`。在 **效果控件** 点 **Mocha** 徽标，从平面纹理清楚的参考帧开始。

2. 用 **Create X-Spline Layer** 圈住共面纹理，按住 **Control** 单击（Windows **右击**）闭合。排除遮挡和变化的内容。根据实际运动，在位移、缩放、旋转之外按需启用 **Shear** 与 **Perspective**。

3. 从参考帧分别向前、向后跟踪。开启 **Show Planar Surface**，将蓝色四角拖至目标输出边界。用 **Show Planar Grid** 检查滑动，保存并关闭 Mocha。

![同一平面上的跟踪区域和四个输出角点](./assets/surface.svg)

4. 在 **跟踪数据（Tracking Data）** 点 **创建跟踪数据（Create Track Data）**，选择已跟踪的样条层。将 **Export Option** 设为 **Corner Pin（边角定位）**，**Layer Export To** 指定全画幅预合成，点 **Apply Export**。

5. 让目标预合成与源素材尺寸、起始时间和时长一致。外层保留默认变换，内部调整内容。需要前景遮挡时，在上方叠加用蒙版分离的前景副本。

![边角定位目标位于前景遮罩和源素材之间](./assets/export.svg)
