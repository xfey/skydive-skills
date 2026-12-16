---
name: unreal-engine-mesh-import
title: "Interchange管线与FBX导入选项"
description: "导入和重新导入时控制网格拆分、着色与骨架复用。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Interchange", "FBX", "Reimport"]
sources:
  - title: "Epic Games · 使用虚幻引擎中的交换导入资产"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/importing-assets-using-interchange-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎FBX导入选项参考"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/fbx-import-options-reference-in-unreal-engine?application_version=5.6"
---

# Interchange管线与FBX导入选项

**内容浏览器 → 导入 → 选择FBX → 打开**

导入和重新导入时控制网格拆分、着色与骨架复用。

- 对话框取决于当前导入器。在 **交换管线配置（Interchange Pipeline Configuration）** 中选择堆栈内的管线，展开网格体、材质与动画类别。

- 在FBX导入选项中选择静态或骨骼导入。**合并网格体**将静态对象合为一个资产，关闭可分别编辑。

- **导入法线和切线**保留源着色，**计算法线**则重建。缩放为1时应保证单位已正确换算为厘米。

![管线 / 选项 · 网格 / 法线 · 重新导入 / 保留引用](./assets/controls.svg)

- 仅导入动画时选择兼容的**骨架**，关闭导入网格体，开启导入动画，检查帧范围。

- 对现有资产使用**重新导入**以保留引用。材质插槽名称或骨架层级改变后可能仍需重新映射。
