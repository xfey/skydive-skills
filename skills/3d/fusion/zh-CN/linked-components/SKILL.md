---
name: fusion-linked-components
title: "外部零部件、衍生与断开关联"
description: "参照完整设计或选定设计对象，控制关联更新的范围。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["外部零部件", "衍生", "断开关联"]
sources:
  - title: "Autodesk Fusion · 复制和重用零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-9EDE876B-6A97-47E9-AB87-F27ADFFDCEE9.htm"
  - title: "Autodesk Fusion · 将设计特征从一个设计衍生到另一个设计中"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-DERIVE.htm"
  - title: "Autodesk Fusion · 断开外部零部件与部件之间的链接"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-BREAK-LINK.htm"
  - title: "Autodesk Fusion · 在部件中更新零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-UPDATE-ASSEMBLY.htm"
---

# 外部零部件、衍生与断开关联

插入的外部零部件保留源文档，衍生特征则把指定对象带入另一设计。

- 在**数据面板**右键单击已保存设计，选**插入到当前设计中**并定位实例。用**在位编辑**在装配环境中修改源设计。

- 从源设计出发，用**实体 → 创建 → 衍生**指定新建或现有目标。若已打开接收设计，用**插入 → 插入衍生对象**选源文件。

![文档之间的关联](./assets/controls.svg)

- 仅选需要的实体、草图、构造几何图元或参数。右键单击时间轴条目，选**编辑衍生特征**调整选择。

- 在混合设计中右键单击外部零部件选**断开关联**。**仅零部件**保留子级链接，**包含子零部件**则一并断开。转为内部副本的部分不再接收源更新。
