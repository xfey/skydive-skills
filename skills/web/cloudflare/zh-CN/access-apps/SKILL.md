---
name: cloudflare-access-apps
title: "自托管 Access 应用与登录方式"
description: "按准确的公共主机名配置身份检查和会话时长。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cloudflare Access", "自托管", "OTP"]
sources:
  - title: "Cloudflare Docs · Publish a self-hosted application to the Internet"
    url: "https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/"
  - title: "Cloudflare Docs · One-time PIN login"
    url: "https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/one-time-pin/"
---

# 自托管 Access 应用与登录方式

**Zero Trust → 访问控制 → 应用程序 → 创建新应用程序**

按准确的公共主机名配置身份检查和会话时长。

- 选择“自托管和私有 → 添加公共主机名”。选择活动域、子域和可选保护路径，匹配用户实际访问的地址。

- 在访问策略中关联或创建“允许”策略，指定电子邮件地址或授权组。无匹配授权时 Access 默认拒绝。

- 邮件 OTP 到“Zero Trust → 集成 → 身份提供商 → 添加新身份提供商 → 一次性 PIN”。验证码自请求起十分钟过期。

![获准邮箱 → 验证码 · 10 分钟 → Access 会话 / 身份提供商组 → 组声明 → 策略判断](./assets/diagram.svg)

- 在登录方式限定身份提供商。若策略依赖企业 IdP 的组声明，需通过能提供该声明的方式登录。邮件 OTP 本身不提供组声明。

- 设置会话时长，创建应用并在隐私窗口测试受保护 URL。通过隧道或源站验证 Access 令牌，防止直连绕过检查。
