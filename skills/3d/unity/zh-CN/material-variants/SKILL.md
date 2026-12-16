---
name: unity-material-variants
title: "材质变体继承与属性锁定"
description: "传播共享材质值，同时限制后代变体对特定属性的修改。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "Material Variant", "Parent", "Lock in children"]
sources:
  - title: "Unity 6 · 创建、修改和应用材质变体"
    url: "https://docs.unity3d.com/cn/current/Manual/materialvariant-tasks.html"
  - title: "Unity 6 · Control material variant properties"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/materialvariant-properties.html"
---

# 材质变体继承与属性锁定

**Project → right-click Material → Create → Rendering → Material Variant**

传播共享材质值，同时限制后代变体对特定属性的修改。

- 未分类菜单选 **Create → Material Variant**。在新材质变体中查看 **Parent**。它沿用父级着色器并继承未修改的属性。

- 在子级修改颜色或纹理，覆盖标记会区分本地值与仍继承父级的属性。

- 右键覆盖项，选 **Revert** 还原单项，或用 **Revert all Overrides** 恢复整个变体的继承。

![Parent 共享着色器 · Variant 本地颜色 · Lock 锁定后代](./assets/controls.svg)

- **Apply to [父级名称]** 向上应用属性值。仍继承该字段的同级变体也会改变。

- 在祖先材质右键属性选 **Lock in children**，后代将无法编辑。需回到加锁的祖先解除。

- 通过对象选择器重新指定 **Parent** 更换来源。切换后检查纹理槽和覆盖项，尤其在着色器不同时。
