---
name: acrobat-certificate-security
title: "证书加密与可复用安全策略"
description: "按收件人分配权限，控制应用策略时是否询问收件人或密码。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["使用证书加密", "安全策略", "收件人"]
sources:
  - title: "使用证书加密 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/encrypt-with-certificates/certificate-encrypt.html"
  - title: "创建证书安全策略"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/security-policies/create-certificate-policy.html"
  - title: "使用密码安全策略保护 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/security-policies/create-password-policy.html"
---

# 证书加密与可复用安全策略

按收件人分配权限，控制应用策略时是否询问收件人或密码。

1. 选`所有工具 > 保护 PDF > 使用证书加密`。在**证书安全性设置**指定加密组件及**加密算法**。此对话框中 128 位 AES 要求 Acrobat 7 及以上，256 位 AES 要求 9 及以上。

2. 用**搜索**查目录身份，或用**浏览**加入证书。将自己的证书也加入以保留访问权。各收件人需要匹配的私钥。选择收件人设置**权限**，点**完成**后保存。

![公钥证书 → 为 A 加密 · 对应私钥 → A 可打开 · 安全策略 → 固定名单或询问](./assets/certificate-security.svg)

3. 重复使用时选**管理安全策略 > 新建 > 使用公钥证书**。可选每次应用时询问收件人，或保留固定名单。核对摘要后点**完成**。

4. **使用密码**策略可选择**在策略中保存密码**或使用时询问。创建策略只保存设置。选中策略点**应用到文档**，再保存 PDF。
