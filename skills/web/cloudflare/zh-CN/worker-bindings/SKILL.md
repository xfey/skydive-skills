---
name: cloudflare-worker-bindings
title: "KV、R2、D1 与服务绑定"
description: "将运行时名称关联到指定存储资源或另一个 Worker。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Workers", "绑定", "KV", "R2", "D1"]
sources:
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/kv/get-started/"
  - title: "Cloudflare Docs · Getting started"
    url: "https://developers.cloudflare.com/d1/get-started/"
  - title: "Cloudflare Docs · Service bindings"
    url: "https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/"
---

# KV、R2、D1 与服务绑定

**Workers 和 Pages → Worker → 绑定 → 添加绑定**

将运行时名称关联到指定存储资源或另一个 Worker。

- 打开调用方 Worker，选绑定类型再点“添加绑定”。变量名是本 Worker 使用的标识，可与资源显示名不同。

- KV 命名空间选择对应键空间，如绑定为 `CONFIG`。R2 存储桶选择对象存储，如绑定为 `FILES`。无需公开存储桶 URL。

- D1 数据库需匹配预期架构和环境。不同 Worker 可分别用 `DB` 指向生产库与测试库。

![CONFIG → KV 命名空间 · FILES → R2 存储桶 · DB → D1 数据库](./assets/diagram.svg)

- 服务绑定选择目标 Worker，若提供入口点选项则一并指定。Worker 之间内部调用无需另建公开路由。

- 保存绑定并按提示部署。在绑定页核对名称、类型和目标。重新绑定会改变资源指向，不会复制数据。
