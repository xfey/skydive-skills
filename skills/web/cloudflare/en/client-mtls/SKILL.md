---
name: cloudflare-client-mtls
title: "Client certificate issuance and mTLS enforcement"
description: "Bind mutual TLS to selected hostnames and reject unverified clients with a WAF rule."
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: en
os: [macos, windows, linux]
tags: ["mTLS", "Client certificates", "WAF"]
sources:
  - title: "Cloudflare Docs · Create a client certificate"
    url: "https://developers.cloudflare.com/ssl/client-certificates/create-a-client-certificate/"
  - title: "Cloudflare Docs · Enable mTLS"
    url: "https://developers.cloudflare.com/ssl/client-certificates/enable-mtls/"
---

# Client certificate issuance and mTLS enforcement

**Zone → SSL/TLS → Client Certificates**

Bind mutual TLS to selected hostnames and reject unverified clients with a WAF rule.

- Select **Add Certificate**. Generate a key pair with Cloudflare or submit a CSR. Set **Certificate Validity → Continue**. Save the certificate and any generated private key while displayed.

- Install the pair in the client’s certificate store. Issue separate identities for devices that must be revoked independently.

- Open **Hosts → Edit**, add a proxied name such as `api.example.com` and save. This requests client credentials during TLS negotiation.

![Client cert → Verified → Continue / No certificate → Host + unverified → WAF Block](./assets/diagram.svg)

- Select **Create mTLS Rule**. For **Block**, scope the negative test to that host, e.g. `http.host eq "api.example.com" and not cf.tls_client_auth.cert_verified`.

- Include revoked credentials in the rejection policy using `cf.tls_client_auth.cert_revoked` where applicable. Compare requests with and without a certificate in Security Events.
