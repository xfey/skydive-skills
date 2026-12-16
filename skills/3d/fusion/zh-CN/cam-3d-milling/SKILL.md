---
name: fusion-cam-3d-milling
title: "3D 自适应粗加工与平行精加工"
description: "限制体积粗加工区域，针对残料生成路径，控制精加工残留高度。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["3D 自适应粗加工", "残料加工", "平行"]
sources:
  - title: "Autodesk Fusion · 生成 3D 自适应粗加工刀具路径"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/3D-ADAPTIVE-STEPS.htm"
  - title: "Autodesk Fusion · 3D 自适应粗加工参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUID09E44604-DAD8-47D6-ADC6-C100869DE724.htm"
  - title: "Autodesk Fusion · 生成平行刀具路径"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/3D-PARALLEL-STEPS.htm"
  - title: "Autodesk Fusion · 平行精加工参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUID17CC1F90-A2A5-4CC3-80EB-B7972E327E0F.htm"
---

# 3D 自适应粗加工与平行精加工

在**制造 → 铣削 → 3D**中，用 **3D 自适应粗加工**去除大块材料，用**平行**生成跟随模型表面的逐行路径。

- **几何图元 → 加工边界**用面、边或草图限定区域。未选边界时按设置中的毛坯范围评估模型。

- 自适应清除中，**最优负载**限制侧向切入量，**最大粗加工下刀步距**限制层深。**加工余量**为精加工预留材料。

![体积去除与曲面加工路径](./assets/controls.svg)

- **残料加工**让后续刀具只加工前序操作留下的材料。指定残料来源可跳过已清除区域。

- 在**平行 → 加工路径**中，0° 沿 +X。减小**步距**可减小残留波峰。输入**剩余材料高度**反算步距，或启用**添加垂直加工路径**再加工一组相差 90° 的路径。
