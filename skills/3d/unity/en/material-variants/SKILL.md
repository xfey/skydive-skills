---
name: unity-material-variants
title: "Material Variant inheritance and property locks"
description: "Propagate shared material values while protecting selected properties throughout a variant hierarchy."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Variant", "Parent", "Lock in children"]
sources:
  - title: "Unity 6 · Create a material variant"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/materialvariant-tasks.html"
  - title: "Unity 6 · Control material variant properties"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/materialvariant-properties.html"
---

# Material Variant inheritance and property locks

**Project → right-click Material → Create → Rendering → Material Variant**

Propagate shared material values while protecting selected properties throughout a variant hierarchy.

- In menus without categories, use **Create → Material Variant**. Inspect **Parent** on the new asset. It uses its parent's shader and inherits unchanged properties.

- Change a color or texture on the child. The override indicator distinguishes this local value from a property still following its parent.

- Right-click an override and choose **Revert** for one field or **Revert all Overrides** to resume inheritance across the variant.

![Parent Shared shader · Variant Local color · Lock Descendants](./assets/controls.svg)

- **Apply to [parent]** promotes a value up the hierarchy. Siblings inheriting that field also change.

- On the ancestor right-click a property and choose **Lock in children**. Descendants can no longer edit it. Toggle at the locking ancestor to release.

- Reassign **Parent** with the object picker to change the source. Inspect texture slots and overrides after switching, especially if the shader differs.
