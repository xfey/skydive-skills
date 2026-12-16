---
name: unity-humanoid-retarget
title: "人形 Avatar 映射与动画重定向"
description: "用统一姿势校验不同骨架，在不同比例的模型间复用动画控制器。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Humanoid", "Avatar", "Mapping", "Retargeting"]
sources:
  - title: "Unity 6 · 导入带有人形动画的模型"
    url: "https://docs.unity3d.com/cn/current/Manual/ConfiguringtheAvatar.html"
  - title: "Unity 6 · 重定向人形角色动画"
    url: "https://docs.unity3d.com/cn/current/Manual/Retargeting.html"
---

# 人形 Avatar 映射与动画重定向

**FBX → Rig → Humanoid → Create From This Model → Apply**

用统一姿势校验不同骨架，在不同比例的模型间复用动画控制器。

- 单击 **Configure** 进入 Avatar 配置界面，按提示保存当前场景更改。

- 在 **Mapping** 选择 **Mapping → Automap**。实心圆为必需骨骼，将对应骨骼变换拖入缺失槽。

- 核对左右肢体与脊柱链。纠正映射后选 **Pose → Enforce T-Pose**。映射有效仍可能存在扭转问题。

![Skeleton 源骨架 · Avatar 标准 T 姿势 · Target 目标独立映射](./assets/controls.svg)

- 在 **Muscles & Settings** 拖动预览滑块。关节塌陷时调整单项范围，按 **Apply** 与 **Done** 退出。

- 单独配置另一模型。各自 **Animator** 使用自己的 Avatar，再指定同一个含人形剪辑的 Controller。

- 重定向通过人体肌肉映射传递动作。Generic 剪辑按变换路径寻址，无法利用这种跨骨架映射。
