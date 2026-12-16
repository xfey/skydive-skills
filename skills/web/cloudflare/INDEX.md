# Cloudflare Dashboard — Skills Index

Manage DNS, TLS, rules, caching, WAF, Workers, Pages, storage and Zero Trust in the Cloudflare Dashboard.

在 Cloudflare 仪表板中管理 DNS、TLS、规则、缓存、WAF、Workers、Pages、存储及零信任访问。

- **Category**: `web`
- **Languages**: `en`, `zh-CN`
- **Skills**: 78

## English (`en`)

Direct index: [`./en/INDEX.md`](./en/INDEX.md)

### DNS & Mail

- **[Add a site and move nameservers](./en/nameserver-cutover/SKILL.md)** — Move authoritative DNS to Cloudflare while keeping mail and web records intact. `Nameservers`, `DNS`, `Onboarding`
- **[A, AAAA and CNAME targets and TTL](./en/address-records/SKILL.md)** — Map names to addresses or aliases and plan around resolver caches. `A`, `AAAA`, `CNAME`, `TTL`
- **[MX, TXT, SRV and CAA fields](./en/service-records/SKILL.md)** — Publish mail exchangers, verification strings, service ports and CA restrictions. `MX`, `TXT`, `SRV`, `CAA`
- **[Orange cloud and DNS-only routing](./en/proxy-status/SKILL.md)** — Select the web proxy or direct resolution for each hostname and verification method. `Proxied`, `DNS only`, `Orange cloud`
- **[Apex CNAME flattening and verification](./en/cname-flattening/SKILL.md)** — Predict when an alias returns IP addresses and when clients can see the CNAME. `CNAME`, `Apex`, `Flattening`
- **[BIND zone file import and export](./en/zone-files/SKILL.md)** — Preserve absolute targets and Cloudflare proxy attributes across a bulk DNS edit. `BIND`, `Zone file`, `DNS`
- **[DNSSEC signing and registrar DS records](./en/dnssec/SKILL.md)** — Connect the signed zone to the parent and retire delegation data in the correct order. `DNSSEC`, `DS`, `DNSKEY`
- **[Pages apex domains and external subdomains](./en/pages-domains/SKILL.md)** — Register the hostname with Pages before pointing DNS at the deployment. `Pages`, `Custom domains`, `CNAME`
- **[Custom email addresses and catch-all routing](./en/email-routing/SKILL.md)** — Forward matching recipients to verified inboxes and define the fallback for unmatched mail. `Email Routing`, `MX`, `Catch-all`
- **[SPF, DKIM and DMARC record checks](./en/email-authentication/SKILL.md)** — Use the email security wizard and DNS editor to align sending domains and authentication. `SPF`, `DKIM`, `DMARC`

### TLS

- **[Encryption modes across both TLS hops](./en/encryption-modes/SKILL.md)** — Choose the origin protocol and certificate checks for proxied traffic. `SSL/TLS`, `Flexible`, `Full (strict)`
- **[Universal SSL coverage and TLS versions](./en/edge-certificates/SKILL.md)** — Match a proxied hostname to an active certificate and negotiate compatible TLS versions. `Universal SSL`, `TLS`, `Edge certificates`
- **[HTTPS redirects and mixed content rewrites](./en/https-upgrades/SKILL.md)** — Distinguish a visitor redirect from resource URL rewriting and opportunistic transport. `HTTPS`, `Redirect`, `Mixed content`
- **[HSTS lifetime, subdomains and preload](./en/hsts/SKILL.md)** — Stage browser-enforced HTTPS without locking out subdomains during rollback. `HSTS`, `Preload`, `max-age`
- **[Issue and install an Origin CA certificate](./en/origin-ca/SKILL.md)** — Pair an origin certificate with its private key for verified HTTPS from Cloudflare. `Origin CA`, `PEM`, `Full (strict)`
- **[Authenticated Origin Pulls and server trust](./en/origin-pulls/SKILL.md)** — Require Cloudflare to present a client certificate on the origin connection. `Authenticated Origin Pulls`, `AOP`, `mTLS`
- **[Client certificate issuance and mTLS enforcement](./en/client-mtls/SKILL.md)** — Bind mutual TLS to selected hostnames and reject unverified clients with a WAF rule. `mTLS`, `Client certificates`, `WAF`
- **[Custom hostnames and SaaS fallback origin](./en/custom-hostnames/SKILL.md)** — Track hostname ownership and edge certificate issuance independently for customer domains. `Cloudflare for SaaS`, `Custom Hostnames`, `DCV`

### Rules

- **[Expression Builder, sets and grouped conditions](./en/rule-expressions/SKILL.md)** — Combine hostname, path and request fields without broadening the match accidentally. `Rules language`, `Expression Builder`, `Filters`
- **[Rules phases and Page Rules migration](./en/rule-order/SKILL.md)** — Split legacy Page Rules by action and predict which match can still execute. `Rulesets`, `Page Rules`, `Execution order`
- **[Rules simulator and request evaluation](./en/rules-simulator/SKILL.md)** — Reproduce a request’s matching conditions and read the ordered evaluation steps. `Rules simulator`, `Trace`, `Request headers`
- **[Canonical www and apex redirects](./en/single-redirects/SKILL.md)** — Move a hostname while retaining paths, query strings and the intended HTTP method. `Single Redirects`, `301`, `308`
- **[Bulk redirect lists and subpath matching](./en/bulk-redirects/SKILL.md)** — Activate account-level URL mappings and control how suffixes propagate. `Bulk Redirects`, `CSV`, `Subpath`
- **[Pages static redirects and headers](./en/pages-static-rules/SKILL.md)** — Check which uploaded static files control redirects, internal rewrites and response headers. `Pages`, `_redirects`, `_headers`
- **[Cache eligibility and TTL overrides](./en/cache-rules/SKILL.md)** — Set public cache eligibility and exclude personalized responses before tuning lifetimes. `Cache Rules`, `Edge TTL`, `Bypass`
- **[URL path rewrites and query replacement](./en/url-rewrites/SKILL.md)** — Translate an incoming URL internally while keeping the browser address stable. `Transform Rules`, `URL Rewrite`, `Path`
- **[Request and response header transforms](./en/header-transforms/SKILL.md)** — Set, remove or append headers on the correct side of the cache. `Transform Rules`, `Request headers`, `Response headers`
- **[Origin DNS, Host, SNI and destination port](./en/origin-rules/SKILL.md)** — Separate the upstream network endpoint from the virtual host and TLS name. `Origin Rules`, `Host`, `SNI`, `Resolve Override`
- **[Per-path configuration overrides](./en/configuration-rules/SKILL.md)** — Apply selected SSL, security and script settings only to matching requests. `Configuration Rules`, `Rocket Loader`, `SSL`

### Cache & Speed

- **[Targeted cache purge and Purge Everything](./en/purge-cache/SKILL.md)** — Invalidate the smallest set of stale edge objects, including URL variants. `Purge Cache`, `Cache-Tag`, `Prefix`
- **[Caching Level and Browser Cache TTL](./en/cache-defaults/SKILL.md)** — Control query-string variants separately from how long visitors reuse a response. `Browser Cache TTL`, `Caching Level`, `Query string`
- **[Custom cache keys and variant isolation](./en/cache-keys/SKILL.md)** — Share identical responses without collapsing meaningful language or version variants. `Cache Key`, `Query string`, `Cookies`
- **[Development Mode and stale asset isolation](./en/development-mode/SKILL.md)** — Separate temporary edge bypass from invalidation and browser caching. `Development Mode`, `Cache bypass`, `Polish`
- **[Tiered Cache and Cache Reserve eligibility](./en/tiered-cache/SKILL.md)** — Consolidate edge misses and retain eligible objects beyond ordinary edge eviction. `Tiered Cache`, `Smart Tiered Cache`, `Cache Reserve`
- **[Brotli and compression negotiation](./en/compression/SKILL.md)** — Set response compression by content type and inspect the encoding actually negotiated. `Brotli`, `Gzip`, `Zstandard`
- **[HTTP/2, HTTP/3 and 103 Early Hints](./en/protocols/SKILL.md)** — Negotiate visitor protocols and start loading critical assets before the final response. `HTTP/2`, `HTTP/3`, `QUIC`, `Early Hints`
- **[Rocket Loader timing and script exclusions](./en/rocket-loader/SKILL.md)** — Defer JavaScript and isolate dependencies that require the original timing. `Rocket Loader`, `Auto Minify`, `JavaScript`
- **[Polish and URL image transformations](./en/images/SKILL.md)** — Choose transparent optimization or explicit resizing, cropping and format variants. `Polish`, `Mirage`, `Image Transformations`

### Security

- **[WAF custom expressions and actions](./en/waf-custom-rules/SKILL.md)** — Combine request signals and choose blocking, browser challenges or limited exceptions. `WAF`, `Custom Rules`, `Managed Challenge`
- **[Managed rulesets and narrow WAF exceptions](./en/managed-waf/SKILL.md)** — Deploy managed protection and adjust a confirmed false positive by rule ID. `Managed rules`, `OWASP`, `WAF`
- **[Rate counters, periods and mitigation timeout](./en/rate-limiting/SKILL.md)** — Separate requests that increment a counter from those subject to the action. `Rate limiting`, `Counting expression`, `Period`
- **[Under Attack Mode and HTTP DDoS overrides](./en/ddos/SKILL.md)** — Distinguish temporary browser checks from automatic DDoS mitigation. `DDoS`, `Under Attack Mode`, `Security Level`
- **[Bot Fight Mode and Super Bot Fight Mode](./en/bots/SKILL.md)** — Choose zone-wide bot checks or category actions with targeted exceptions. `Bot Fight Mode`, `Super Bot Fight Mode`, `Verified bots`
- **[IP Access Rules and account scope](./en/ip-access/SKILL.md)** — Apply an address or ASN action to one site or all sites in an account. `IP Access Rules`, `ASN`, `Allow`
- **[Ray ID lookup and rule-match debugging](./en/security-events/SKILL.md)** — Trace a denial to the security service and rule that produced it. `Security Events`, `Ray ID`, `WAF`
- **[Turnstile widget modes, hostnames and keys](./en/turnstile/SKILL.md)** — Bind a widget to permitted domains and separate public rendering from server validation. `Turnstile`, `Sitekey`, `Siteverify`
- **[Page Shield script inventory and CSP rules](./en/page-shield/SKILL.md)** — Monitor browser-loaded resources and stage Content Security Policy enforcement. `Page Shield`, `Client-side security`, `CSP`

### Platform

- **[Pages Git integration and build output](./en/pages-git/SKILL.md)** — Connect a repository and align the build root, command and publish directory. `Pages`, `Git`, `Build settings`
- **[Preview branches and production rollback](./en/pages-previews/SKILL.md)** — Select branches for previews, protect preview URLs and restore a production deployment. `Pages`, `Preview deployments`, `Rollback`
- **[Worker deployments and version rollback](./en/worker-deployments/SKILL.md)** — Distinguish saved Worker versions, deployed traffic and persistent data. `Workers`, `Deployments`, `Versions`
- **[Worker Routes versus Custom Domains](./en/worker-routing/SKILL.md)** — Intercept selected paths on an existing origin or make a Worker the origin. `Workers`, `Routes`, `Custom Domains`
- **[Worker environment variables and secrets](./en/worker-secrets/SKILL.md)** — Choose visible runtime configuration or a write-only secret and rotate it across versions. `Workers`, `Environment variables`, `Secrets`
- **[KV, R2, D1 and service bindings](./en/worker-bindings/SKILL.md)** — Map runtime names to specific storage resources or another Worker. `Workers`, `Bindings`, `KV`, `R2`, `D1`
- **[Cron Triggers and scheduled events](./en/cron-triggers/SKILL.md)** — Schedule a deployed handler in UTC and inspect its execution history. `Workers`, `Cron Triggers`, `UTC`
- **[R2 bucket objects and public domains](./en/r2-buckets/SKILL.md)** — Upload an object and control public access through a custom domain or development URL. `R2`, `Buckets`, `r2.dev`
- **[R2 CORS policies and browser preflight](./en/r2-cors/SKILL.md)** — Match a browser origin, request method and headers without changing object permissions. `R2`, `CORS`, `Preflight`
- **[R2 S3 credentials and bucket scope](./en/r2-s3-tokens/SKILL.md)** — Issue bucket-scoped S3 keys and select the correct endpoint. `R2`, `S3`, `Access Key ID`
- **[KV namespaces and key-value browsing](./en/kv-browser/SKILL.md)** — Browse stored values, edit a key and account for delayed regional visibility. `Workers KV`, `Namespace`, `KV Pairs`
- **[D1 table inspection and SQL Console](./en/d1-console/SKILL.md)** — Find tables and preview bounded query results in a deployed SQLite database. `D1`, `SQLite`, `Console`

### Zero Trust

- **[Dashboard-managed tunnels and connector tokens](./en/tunnel-connectors/SKILL.md)** — Connect cloudflared to Cloudflare and distinguish connector health from service reachability. `Cloudflare Tunnel`, `cloudflared`, `Connectors`
- **[Published applications and tunnel origin TLS](./en/tunnel-routes/SKILL.md)** — Map a public hostname to a local service and verify the last TLS hop. `Tunnel`, `Public Hostnames`, `No TLS Verify`
- **[Private tunnel routes and split tunneling](./en/private-routes/SKILL.md)** — Route enrolled devices to a private network without publishing a public application. `Zero Trust`, `CIDR`, `Cloudflare One Client`
- **[Self-hosted Access applications and sign-in](./en/access-apps/SKILL.md)** — Protect an exact public hostname with identity checks and a defined session lifetime. `Cloudflare Access`, `Self-hosted`, `OTP`
- **[Access policy logic and precedence](./en/access-policies/SKILL.md)** — Combine Include, Require and Exclude rules and predict the first applicable action. `Access policies`, `IdP`, `Rule groups`
- **[Access service tokens and credential rotation](./en/service-tokens/SKILL.md)** — Authorize non-browser clients with a named credential pair and Service Auth policy. `Access`, `Service Auth`, `Service Tokens`
- **[Passkeys for Access login](./en/access-passkeys/SKILL.md)** — Enable passkey sign-in for Access applications and enroll a device authenticator. `Passkeys`, `WebAuthn`, `Access`
- **[Gateway DNS filtering and resolver logs](./en/gateway-dns/SKILL.md)** — Apply allow or block decisions to DNS queries routed through Gateway. `Gateway`, `DNS filtering`, `Zero Trust`

### Ops

- **[Traffic analytics and origin comparisons](./en/http-traffic/SKILL.md)** — Compare requests, bandwidth, cache behavior and response codes across a shared interval. `Analytics`, `HTTP Traffic`, `Status codes`
- **[Live log tail and stored Worker invocations](./en/worker-logs/SKILL.md)** — Follow new invocations and distinguish streamed events from retained logs. `Workers Logs`, `Live`, `Tail`
- **[1000 prohibited IP and 1016 origin DNS errors](./en/origin-dns-errors/SKILL.md)** — Distinguish a forbidden origin endpoint from an unresolvable upstream hostname. `Error 1000`, `Error 1016`, `Origin DNS`
- **[521 refusal, 522 timeout and 523 unreachable origin](./en/origin-connectivity/SKILL.md)** — Find where the connection failed before changing DNS or SSL settings. `Error 521`, `Error 522`, `Error 523`
- **[520 unexpected responses and 524 timeouts](./en/origin-responses/SKILL.md)** — Separate malformed HTTP from a connected origin that is too slow to respond. `Error 520`, `Error 524`, `Proxy Read Timeout`
- **[525 handshake and 526 certificate failures](./en/origin-tls-errors/SKILL.md)** — Isolate origin TLS negotiation from strict validation of the presented certificate. `Error 525`, `Error 526`, `SNI`
- **[ERR_TOO_MANY_REDIRECTS and conflicting policies](./en/redirect-loops/SKILL.md)** — Identify repeated scheme or hostname changes in a redirect chain. `ERR_TOO_MANY_REDIRECTS`, `Flexible`, `Location`
- **[Scoped user and account API tokens](./en/api-tokens/SKILL.md)** — Constrain a token by permission, resource, source IP and expiry. `API Tokens`, `Global API Key`, `Scopes`
- **[Member invitations and permission policies](./en/members/SKILL.md)** — Grant roles at the appropriate scope and audit overlapping memberships. `Members`, `Roles`, `Permission policies`
- **[Audit log filters and resource history](./en/audit-logs/SKILL.md)** — Identify who changed an account resource and separate direct edits from automated follow-up actions. `Audit Logs`, `Resource History`, `Actor`
- **[Dashboard two-factor authentication and recovery](./en/account-2fa/SKILL.md)** — Enroll TOTP or WebAuthn and preserve a way back into the account. `2FA`, `WebAuthn`, `TOTP`, `Backup codes`

## 简体中文 (`zh-CN`)

Direct index: [`./zh-CN/INDEX.md`](./zh-CN/INDEX.md)

### 域名邮件

- **[添加站点与切换名称服务器](./zh-CN/nameserver-cutover/SKILL.md)** — 将权威 DNS 迁至 Cloudflare，保留网站和邮件解析。 `名称服务器`, `DNS`, `添加站点`
- **[A、AAAA、CNAME 目标与 TTL](./zh-CN/address-records/SKILL.md)** — 选择地址或别名解析，按递归解析器缓存时间安排变更。 `A`, `AAAA`, `CNAME`, `TTL`
- **[MX、TXT、SRV 与 CAA 字段](./zh-CN/service-records/SKILL.md)** — 发布邮件交换器、验证文本、服务端口和证书颁发限制。 `MX`, `TXT`, `SRV`, `CAA`
- **[橙云代理与灰云仅 DNS](./zh-CN/proxy-status/SKILL.md)** — 按主机协议和验证方式选择代理或直接解析。 `已代理`, `仅 DNS`, `橙云`
- **[根域 CNAME 扁平化与验证](./zh-CN/cname-flattening/SKILL.md)** — 判断别名何时返回 IP 地址，何时能查到 CNAME 本身。 `CNAME`, `根域`, `扁平化`
- **[BIND 区域文件导入与导出](./zh-CN/zone-files/SKILL.md)** — 批量编辑 DNS 时保留完整目标域名和 Cloudflare 代理属性。 `BIND`, `区域文件`, `DNS`
- **[DNSSEC 签名与注册商 DS 记录](./zh-CN/dnssec/SKILL.md)** — 将已签名区域接入父区信任链，并按顺序撤销委派数据。 `DNSSEC`, `DS`, `DNSKEY`
- **[Pages 根域与外部子域接入](./zh-CN/pages-domains/SKILL.md)** — 先在 Pages 关联主机名，再调整部署的 DNS 指向。 `Pages`, `自定义域`, `CNAME`
- **[自定义邮件地址与全收件路由](./zh-CN/email-routing/SKILL.md)** — 转发至已验证邮箱，并指定未匹配收件人的处理方式。 `电子邮件路由`, `MX`, `全部捕获`
- **[SPF、DKIM 与 DMARC 记录检查](./zh-CN/email-authentication/SKILL.md)** — 用电子邮件安全向导和 DNS 编辑器核对发件域及身份验证。 `SPF`, `DKIM`, `DMARC`

### 证书

- **[两段连接的 SSL/TLS 加密模式](./zh-CN/encryption-modes/SKILL.md)** — 选择代理流量回源协议及源站证书验证方式。 `SSL/TLS`, `灵活`, `完全（严格）`
- **[通用 SSL 覆盖范围与 TLS 版本](./zh-CN/edge-certificates/SKILL.md)** — 检查代理主机的证书覆盖范围及可协商的 TLS 版本。 `通用 SSL`, `TLS`, `边缘证书`
- **[HTTPS 重定向与混合内容重写](./zh-CN/https-upgrades/SKILL.md)** — 区分访客跳转、资源地址改写与机会性传输加密。 `HTTPS`, `重定向`, `混合内容`
- **[HSTS 有效期、子域与预加载](./zh-CN/hsts/SKILL.md)** — 分阶段启用浏览器强制 HTTPS，避免回退时子域无法访问。 `HSTS`, `预加载`, `max-age`
- **[签发与安装 Origin CA 源站证书](./zh-CN/origin-ca/SKILL.md)** — 配对源站证书和私钥，供 Cloudflare 验证 HTTPS 回源。 `Origin CA`, `PEM`, `完全（严格）`
- **[经过身份验证的源服务器拉取与信任方向](./zh-CN/origin-pulls/SKILL.md)** — 要求 Cloudflare 在回源连接上出示客户端证书。 `Authenticated Origin Pulls`, `AOP`, `mTLS`
- **[客户端证书签发与 mTLS 强制验证](./zh-CN/client-mtls/SKILL.md)** — 为指定主机启用双向 TLS，用 WAF 规则拒绝未验证客户端。 `mTLS`, `客户端证书`, `WAF`
- **[自定义主机名与 SaaS 回退源](./zh-CN/custom-hostnames/SKILL.md)** — 分别跟踪客户域名的所有权验证与边缘证书签发。 `Cloudflare for SaaS`, `自定义主机名`, `DCV`

### 规则

- **[表达式生成器、集合与条件分组](./zh-CN/rule-expressions/SKILL.md)** — 组合主机名、路径及请求字段，避免误扩大匹配范围。 `规则语言`, `表达式生成器`, `筛选器`
- **[规则阶段与页面规则迁移](./zh-CN/rule-order/SKILL.md)** — 按动作拆分旧页面规则，判断后续条件是否仍有机会执行。 `规则集`, `页面规则`, `执行顺序`
- **[规则模拟器与请求评估](./zh-CN/rules-simulator/SKILL.md)** — 复现请求匹配条件，按顺序查看评估步骤。 `Rules simulator`, `Trace`, `请求标头`
- **[www 与根域规范重定向](./zh-CN/single-redirects/SKILL.md)** — 切换主机名时保留路径、查询字符串和预期 HTTP 方法。 `单个重定向`, `301`, `308`
- **[批量重定向列表与子路径匹配](./zh-CN/bulk-redirects/SKILL.md)** — 激活帐户级 URL 映射并控制后缀传递。 `批量重定向`, `CSV`, `子路径`
- **[Pages 静态重定向与标头](./zh-CN/pages-static-rules/SKILL.md)** — 检查构建产物中决定重定向、内部重写与响应头的文件。 `Pages`, `_redirects`, `_headers`
- **[缓存资格与 TTL 覆盖](./zh-CN/cache-rules/SKILL.md)** — 限定公共缓存范围，排除个性化响应并设置有效期。 `缓存规则`, `边缘 TTL`, `绕过`
- **[URL 路径重写与查询替换](./zh-CN/url-rewrites/SKILL.md)** — 在内部改写传入 URL，保持浏览器地址不变。 `转换规则`, `URL 重写`, `路径`
- **[请求头与响应头转换](./zh-CN/header-transforms/SKILL.md)** — 根据缓存处理顺序选择修改、移除或追加标头的位置。 `转换规则`, `请求标头`, `响应标头`
- **[回源 DNS、Host、SNI 与目标端口](./zh-CN/origin-rules/SKILL.md)** — 分别指定回源网络端点、虚拟主机与 TLS 名称。 `源站规则`, `Host`, `SNI`, `Resolve Override`
- **[按路径覆盖区域配置](./zh-CN/configuration-rules/SKILL.md)** — 仅对命中的请求调整 SSL、安全性及脚本设置。 `配置规则`, `Rocket Loader`, `SSL`

### 缓存加速

- **[按范围清除缓存与清除所有内容](./zh-CN/purge-cache/SKILL.md)** — 选择最小清除范围，覆盖过期的边缘对象及 URL 变体。 `清除缓存`, `Cache-Tag`, `前缀`
- **[缓存级别与浏览器缓存 TTL](./zh-CN/cache-defaults/SKILL.md)** — 分别设置查询参数变体及访客复用响应的时长。 `浏览器缓存 TTL`, `缓存级别`, `查询字符串`
- **[自定义缓存键与变体隔离](./zh-CN/cache-keys/SKILL.md)** — 复用相同响应，同时区分语言或版本差异。 `缓存键`, `查询字符串`, `Cookies`
- **[开发模式与静态资源旧版本排查](./zh-CN/development-mode/SKILL.md)** — 区分临时绕过边缘缓存、缓存失效与浏览器缓存。 `开发模式`, `绕过缓存`, `Polish`
- **[分层缓存与 Cache Reserve 准入条件](./zh-CN/tiered-cache/SKILL.md)** — 汇聚边缘未命中请求，延长合格对象在边缘被淘汰后的保留时间。 `分层缓存`, `Smart Tiered Cache`, `Cache Reserve`
- **[Brotli 与压缩算法协商](./zh-CN/compression/SKILL.md)** — 按内容类型设置响应压缩并检查实际协商出的编码。 `Brotli`, `Gzip`, `Zstandard`
- **[HTTP/2、HTTP/3 与 103 Early Hints](./zh-CN/protocols/SKILL.md)** — 协商访客协议，在最终响应到达前加载关键资源。 `HTTP/2`, `HTTP/3`, `QUIC`, `Early Hints`
- **[Rocket Loader 执行时机与脚本排除](./zh-CN/rocket-loader/SKILL.md)** — 推迟 JavaScript 执行，识别依赖原始时序的脚本。 `Rocket Loader`, `Auto Minify`, `JavaScript`
- **[Polish 与 URL 图片转换](./zh-CN/images/SKILL.md)** — 选择自动优化或显式设置缩放、裁切和格式变体。 `Polish`, `Mirage`, `图像转换`

### 安全性

- **[WAF 自定义表达式与操作](./zh-CN/waf-custom-rules/SKILL.md)** — 组合请求特征，选择阻止、浏览器质询或限定范围的跳过操作。 `WAF`, `自定义规则`, `托管质询`
- **[托管规则集与 WAF 精细例外](./zh-CN/managed-waf/SKILL.md)** — 部署托管防护，按规则 ID 处理已确认的误报。 `托管规则`, `OWASP`, `WAF`
- **[速率计数、周期与缓解时长](./zh-CN/rate-limiting/SKILL.md)** — 区分计入阈值的请求和触发限制操作的请求。 `速率限制`, `计数表达式`, `周期`
- **[受到攻击模式与 HTTP DDoS 覆盖](./zh-CN/ddos/SKILL.md)** — 区分临时浏览器检查与自动 DDoS 缓解。 `DDoS`, `受到攻击模式`, `安全级别`
- **[机器人攻击模式与超级机器人攻击模式](./zh-CN/bots/SKILL.md)** — 选择全域机器人检查或按类别设置操作与例外。 `Bot Fight Mode`, `Super Bot Fight Mode`, `已验证机器人`
- **[IP 访问规则与帐户范围](./zh-CN/ip-access/SKILL.md)** — 将地址或自治系统操作应用于单个站点或整个帐户。 `IP 访问规则`, `ASN`, `允许`
- **[Ray ID 查询与规则命中排查](./zh-CN/security-events/SKILL.md)** — 从拒绝响应定位实际执行操作的安全服务与规则。 `安全性事件`, `Ray ID`, `WAF`
- **[Turnstile 小组件模式、主机名与密钥](./zh-CN/turnstile/SKILL.md)** — 将小组件限定到允许的域名，区分公开呈现和服务端校验。 `Turnstile`, `Sitekey`, `Siteverify`
- **[Page Shield 脚本清单与 CSP 规则](./zh-CN/page-shield/SKILL.md)** — 监控浏览器加载的资源，分阶段实施内容安全策略。 `Page Shield`, `客户端安全性`, `CSP`

### 开发存储

- **[Pages Git 集成与构建输出](./zh-CN/pages-git/SKILL.md)** — 关联仓库并对齐构建根目录、命令与发布目录。 `Pages`, `Git`, `构建设置`
- **[预览分支与生产回退](./zh-CN/pages-previews/SKILL.md)** — 筛选预览分支、保护预览地址并恢复生产部署。 `Pages`, `预览部署`, `回退`
- **[Worker 部署与版本回退](./zh-CN/worker-deployments/SKILL.md)** — 区分已保存的 Worker 版本、线上流量及持久化数据。 `Workers`, `部署`, `版本`
- **[Worker 路由与自定义域](./zh-CN/worker-routing/SKILL.md)** — 拦截现有源站的指定路径，或直接以 Worker 作为源站。 `Workers`, `路由`, `自定义域`
- **[Worker 环境变量与机密](./zh-CN/worker-secrets/SKILL.md)** — 选择可见运行配置或只写机密，并跨版本轮换。 `Workers`, `环境变量`, `机密`
- **[KV、R2、D1 与服务绑定](./zh-CN/worker-bindings/SKILL.md)** — 将运行时名称关联到指定存储资源或另一个 Worker。 `Workers`, `绑定`, `KV`, `R2`, `D1`
- **[Cron 触发器与定时事件](./zh-CN/cron-triggers/SKILL.md)** — 按 UTC 调度已部署的处理程序并查看执行记录。 `Workers`, `Cron 触发器`, `UTC`
- **[R2 存储桶对象与公开域名](./zh-CN/r2-buckets/SKILL.md)** — 上传对象，通过自定义域或开发 URL 控制公共访问。 `R2`, `存储桶`, `r2.dev`
- **[R2 CORS 策略与浏览器预检](./zh-CN/r2-cors/SKILL.md)** — 匹配浏览器来源、方法和标头，保持对象权限独立。 `R2`, `CORS`, `预检`
- **[R2 S3 凭据与存储桶范围](./zh-CN/r2-s3-tokens/SKILL.md)** — 签发限定存储桶的 S3 密钥并选择正确端点。 `R2`, `S3`, `Access Key ID`
- **[KV 命名空间与键值浏览](./zh-CN/kv-browser/SKILL.md)** — 浏览已存储值、编辑键并判断跨区域可见性延迟。 `Workers KV`, `命名空间`, `KV Pairs`
- **[D1 表浏览与 SQL 控制台](./zh-CN/d1-console/SKILL.md)** — 在已部署的 SQLite 数据库中查看表和限定行数的查询结果。 `D1`, `SQLite`, `控制台`

### 零信任

- **[面板托管的隧道与连接器令牌](./zh-CN/tunnel-connectors/SKILL.md)** — 连接 cloudflared 与 Cloudflare，区分连接器健康状态和服务可达性。 `Cloudflare Tunnel`, `cloudflared`, `连接器`
- **[发布应用与隧道回源 TLS](./zh-CN/tunnel-routes/SKILL.md)** — 将公共主机映射到本地服务并验证最后一段 TLS。 `隧道`, `公共主机名`, `No TLS Verify`
- **[隧道私有路由与拆分隧道](./zh-CN/private-routes/SKILL.md)** — 让已注册设备访问私网，无需发布公共应用。 `Zero Trust`, `CIDR`, `Cloudflare One Client`
- **[自托管 Access 应用与登录方式](./zh-CN/access-apps/SKILL.md)** — 按准确的公共主机名配置身份检查和会话时长。 `Cloudflare Access`, `自托管`, `OTP`
- **[Access 策略逻辑与优先级](./zh-CN/access-policies/SKILL.md)** — 组合包含、要求和排除规则，判断优先执行的操作。 `访问策略`, `IdP`, `规则组`
- **[Access 服务令牌与凭据轮换](./zh-CN/service-tokens/SKILL.md)** — 使用具名凭据对和服务身份验证策略授权非浏览器客户端。 `Access`, `Service Auth`, `服务令牌`
- **[Access 登录通行密钥](./zh-CN/access-passkeys/SKILL.md)** — 为 Access 应用启用通行密钥登录并注册设备验证器。 `通行密钥`, `WebAuthn`, `Access`
- **[Gateway DNS 筛选与解析日志](./zh-CN/gateway-dns/SKILL.md)** — 对经过 Gateway 的 DNS 查询执行允许或阻止操作。 `Gateway`, `DNS 筛选`, `Zero Trust`

### 运维

- **[流量分析与源站对照](./zh-CN/http-traffic/SKILL.md)** — 在同一时间范围比较请求、带宽、缓存行为和响应码。 `分析`, `HTTP 流量`, `状态码`
- **[实时日志跟踪与 Worker 调用记录](./zh-CN/worker-logs/SKILL.md)** — 跟踪新调用，区分实时事件与持久日志。 `Workers Logs`, `实时`, `Tail`
- **[1000 禁止的 IP 与 1016 源站 DNS 错误](./zh-CN/origin-dns-errors/SKILL.md)** — 区分禁止使用的源站端点与无法解析的上游主机名。 `错误 1000`, `错误 1016`, `Origin DNS`
- **[521 拒绝、522 超时与 523 源站不可达](./zh-CN/origin-connectivity/SKILL.md)** — 在更改 DNS 或 SSL 前定位连接失败阶段。 `错误 521`, `错误 522`, `错误 523`
- **[520 异常响应与 524 超时](./zh-CN/origin-responses/SKILL.md)** — 区分无效 HTTP 响应与已连接但响应过慢的源站。 `错误 520`, `错误 524`, `Proxy Read Timeout`
- **[525 握手失败与 526 证书无效](./zh-CN/origin-tls-errors/SKILL.md)** — 区分回源 TLS 协商与严格模式下的证书验证。 `错误 525`, `错误 526`, `SNI`
- **[ERR_TOO_MANY_REDIRECTS 与策略冲突](./zh-CN/redirect-loops/SKILL.md)** — 沿重定向链定位反复切换的协议或主机名。 `ERR_TOO_MANY_REDIRECTS`, `灵活`, `Location`
- **[用户与帐户 API 令牌权限范围](./zh-CN/api-tokens/SKILL.md)** — 按权限、资源、来源 IP 和有效期限制令牌。 `API 令牌`, `全局 API 密钥`, `范围`
- **[成员邀请与权限策略](./zh-CN/members/SKILL.md)** — 在适当范围授予角色，检查重叠授权。 `成员`, `角色`, `权限策略`
- **[审核日志筛选与资源历史](./zh-CN/audit-logs/SKILL.md)** — 查明帐户资源的修改者，区分直接编辑与后续自动操作。 `审核日志`, `资源历史`, `操作者`
- **[仪表板双重身份验证与恢复](./zh-CN/account-2fa/SKILL.md)** — 注册 TOTP 或 WebAuthn 并保留帐户恢复方式。 `2FA`, `WebAuthn`, `TOTP`, `备用代码`
