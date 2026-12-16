---
name: cloudflare-r2-s3-tokens
title: "R2 S3 credentials and bucket scope"
description: "Issue bucket-scoped S3 keys and select the correct endpoint."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["R2", "S3", "Access Key ID"]
sources:
  - title: "Cloudflare Docs · Authentication"
    url: "https://developers.cloudflare.com/r2/api/tokens/"
---

# R2 S3 credentials and bucket scope

**R2 object storage → Overview → Account Details → API Tokens → Manage**

Issue bucket-scoped S3 keys and select the correct endpoint.

- Choose **Create Account API token** for account ownership or **Create User API token** for access tied to the current member. Give each integration a distinct name.

- Select **Object Read** for downloads or **Object Read and Write** for uploads and changes. Admin permissions also affect bucket management.

- Select specific buckets and set an appropriate expiry where available. Create the token and copy **Access Key ID** and **Secret Access Key** immediately. The secret appears once.

![Access key ID → Secret access key → Signed request / S3 endpoint → Bucket scope → Object access](./assets/diagram.svg)

- For an S3 client use `https://<ACCOUNT_ID>.r2.cloudflarestorage.com` and region `auto` where accepted. Jurisdictional buckets require the corresponding endpoint shown in R2.

- Use the S3 key pair in the client’s credential fields. Public delivery URLs and Cloudflare bearer tokens serve different interfaces. Rotate by testing the new pair before revocation.
