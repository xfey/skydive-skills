# Cloudflare Dashboard Skills Index (English)

Manage DNS, TLS, rules, caching, WAF, Workers, Pages, storage and Zero Trust in the Cloudflare Dashboard.

## DNS & Mail

- **[Add a site and move nameservers](./nameserver-cutover/SKILL.md)**
  - Move authoritative DNS to Cloudflare while keeping mail and web records intact.
  - `Nameservers` · `DNS` · `Onboarding`
- **[A, AAAA and CNAME targets and TTL](./address-records/SKILL.md)**
  - Map names to addresses or aliases and plan around resolver caches.
  - `A` · `AAAA` · `CNAME` · `TTL`
- **[MX, TXT, SRV and CAA fields](./service-records/SKILL.md)**
  - Publish mail exchangers, verification strings, service ports and CA restrictions.
  - `MX` · `TXT` · `SRV` · `CAA`
- **[Orange cloud and DNS-only routing](./proxy-status/SKILL.md)**
  - Select the web proxy or direct resolution for each hostname and verification method.
  - `Proxied` · `DNS only` · `Orange cloud`
- **[Apex CNAME flattening and verification](./cname-flattening/SKILL.md)**
  - Predict when an alias returns IP addresses and when clients can see the CNAME.
  - `CNAME` · `Apex` · `Flattening`
- **[BIND zone file import and export](./zone-files/SKILL.md)**
  - Preserve absolute targets and Cloudflare proxy attributes across a bulk DNS edit.
  - `BIND` · `Zone file` · `DNS`
- **[DNSSEC signing and registrar DS records](./dnssec/SKILL.md)**
  - Connect the signed zone to the parent and retire delegation data in the correct order.
  - `DNSSEC` · `DS` · `DNSKEY`
- **[Pages apex domains and external subdomains](./pages-domains/SKILL.md)**
  - Register the hostname with Pages before pointing DNS at the deployment.
  - `Pages` · `Custom domains` · `CNAME`
- **[Custom email addresses and catch-all routing](./email-routing/SKILL.md)**
  - Forward matching recipients to verified inboxes and define the fallback for unmatched mail.
  - `Email Routing` · `MX` · `Catch-all`
- **[SPF, DKIM and DMARC record checks](./email-authentication/SKILL.md)**
  - Use the email security wizard and DNS editor to align sending domains and authentication.
  - `SPF` · `DKIM` · `DMARC`

## TLS

- **[Encryption modes across both TLS hops](./encryption-modes/SKILL.md)**
  - Choose the origin protocol and certificate checks for proxied traffic.
  - `SSL/TLS` · `Flexible` · `Full (strict)`
- **[Universal SSL coverage and TLS versions](./edge-certificates/SKILL.md)**
  - Match a proxied hostname to an active certificate and negotiate compatible TLS versions.
  - `Universal SSL` · `TLS` · `Edge certificates`
- **[HTTPS redirects and mixed content rewrites](./https-upgrades/SKILL.md)**
  - Distinguish a visitor redirect from resource URL rewriting and opportunistic transport.
  - `HTTPS` · `Redirect` · `Mixed content`
- **[HSTS lifetime, subdomains and preload](./hsts/SKILL.md)**
  - Stage browser-enforced HTTPS without locking out subdomains during rollback.
  - `HSTS` · `Preload` · `max-age`
- **[Issue and install an Origin CA certificate](./origin-ca/SKILL.md)**
  - Pair an origin certificate with its private key for verified HTTPS from Cloudflare.
  - `Origin CA` · `PEM` · `Full (strict)`
- **[Authenticated Origin Pulls and server trust](./origin-pulls/SKILL.md)**
  - Require Cloudflare to present a client certificate on the origin connection.
  - `Authenticated Origin Pulls` · `AOP` · `mTLS`
- **[Client certificate issuance and mTLS enforcement](./client-mtls/SKILL.md)**
  - Bind mutual TLS to selected hostnames and reject unverified clients with a WAF rule.
  - `mTLS` · `Client certificates` · `WAF`
- **[Custom hostnames and SaaS fallback origin](./custom-hostnames/SKILL.md)**
  - Track hostname ownership and edge certificate issuance independently for customer domains.
  - `Cloudflare for SaaS` · `Custom Hostnames` · `DCV`

## Rules

- **[Expression Builder, sets and grouped conditions](./rule-expressions/SKILL.md)**
  - Combine hostname, path and request fields without broadening the match accidentally.
  - `Rules language` · `Expression Builder` · `Filters`
- **[Rules phases and Page Rules migration](./rule-order/SKILL.md)**
  - Split legacy Page Rules by action and predict which match can still execute.
  - `Rulesets` · `Page Rules` · `Execution order`
- **[Rules simulator and request evaluation](./rules-simulator/SKILL.md)**
  - Reproduce a request’s matching conditions and read the ordered evaluation steps.
  - `Rules simulator` · `Trace` · `Request headers`
- **[Canonical www and apex redirects](./single-redirects/SKILL.md)**
  - Move a hostname while retaining paths, query strings and the intended HTTP method.
  - `Single Redirects` · `301` · `308`
- **[Bulk redirect lists and subpath matching](./bulk-redirects/SKILL.md)**
  - Activate account-level URL mappings and control how suffixes propagate.
  - `Bulk Redirects` · `CSV` · `Subpath`
- **[Pages static redirects and headers](./pages-static-rules/SKILL.md)**
  - Check which uploaded static files control redirects, internal rewrites and response headers.
  - `Pages` · `_redirects` · `_headers`
- **[Cache eligibility and TTL overrides](./cache-rules/SKILL.md)**
  - Set public cache eligibility and exclude personalized responses before tuning lifetimes.
  - `Cache Rules` · `Edge TTL` · `Bypass`
- **[URL path rewrites and query replacement](./url-rewrites/SKILL.md)**
  - Translate an incoming URL internally while keeping the browser address stable.
  - `Transform Rules` · `URL Rewrite` · `Path`
- **[Request and response header transforms](./header-transforms/SKILL.md)**
  - Set, remove or append headers on the correct side of the cache.
  - `Transform Rules` · `Request headers` · `Response headers`
- **[Origin DNS, Host, SNI and destination port](./origin-rules/SKILL.md)**
  - Separate the upstream network endpoint from the virtual host and TLS name.
  - `Origin Rules` · `Host` · `SNI` · `Resolve Override`
- **[Per-path configuration overrides](./configuration-rules/SKILL.md)**
  - Apply selected SSL, security and script settings only to matching requests.
  - `Configuration Rules` · `Rocket Loader` · `SSL`

## Cache & Speed

- **[Targeted cache purge and Purge Everything](./purge-cache/SKILL.md)**
  - Invalidate the smallest set of stale edge objects, including URL variants.
  - `Purge Cache` · `Cache-Tag` · `Prefix`
- **[Caching Level and Browser Cache TTL](./cache-defaults/SKILL.md)**
  - Control query-string variants separately from how long visitors reuse a response.
  - `Browser Cache TTL` · `Caching Level` · `Query string`
- **[Custom cache keys and variant isolation](./cache-keys/SKILL.md)**
  - Share identical responses without collapsing meaningful language or version variants.
  - `Cache Key` · `Query string` · `Cookies`
- **[Development Mode and stale asset isolation](./development-mode/SKILL.md)**
  - Separate temporary edge bypass from invalidation and browser caching.
  - `Development Mode` · `Cache bypass` · `Polish`
- **[Tiered Cache and Cache Reserve eligibility](./tiered-cache/SKILL.md)**
  - Consolidate edge misses and retain eligible objects beyond ordinary edge eviction.
  - `Tiered Cache` · `Smart Tiered Cache` · `Cache Reserve`
- **[Brotli and compression negotiation](./compression/SKILL.md)**
  - Set response compression by content type and inspect the encoding actually negotiated.
  - `Brotli` · `Gzip` · `Zstandard`
- **[HTTP/2, HTTP/3 and 103 Early Hints](./protocols/SKILL.md)**
  - Negotiate visitor protocols and start loading critical assets before the final response.
  - `HTTP/2` · `HTTP/3` · `QUIC` · `Early Hints`
- **[Rocket Loader timing and script exclusions](./rocket-loader/SKILL.md)**
  - Defer JavaScript and isolate dependencies that require the original timing.
  - `Rocket Loader` · `Auto Minify` · `JavaScript`
- **[Polish and URL image transformations](./images/SKILL.md)**
  - Choose transparent optimization or explicit resizing, cropping and format variants.
  - `Polish` · `Mirage` · `Image Transformations`

## Security

- **[WAF custom expressions and actions](./waf-custom-rules/SKILL.md)**
  - Combine request signals and choose blocking, browser challenges or limited exceptions.
  - `WAF` · `Custom Rules` · `Managed Challenge`
- **[Managed rulesets and narrow WAF exceptions](./managed-waf/SKILL.md)**
  - Deploy managed protection and adjust a confirmed false positive by rule ID.
  - `Managed rules` · `OWASP` · `WAF`
- **[Rate counters, periods and mitigation timeout](./rate-limiting/SKILL.md)**
  - Separate requests that increment a counter from those subject to the action.
  - `Rate limiting` · `Counting expression` · `Period`
- **[Under Attack Mode and HTTP DDoS overrides](./ddos/SKILL.md)**
  - Distinguish temporary browser checks from automatic DDoS mitigation.
  - `DDoS` · `Under Attack Mode` · `Security Level`
- **[Bot Fight Mode and Super Bot Fight Mode](./bots/SKILL.md)**
  - Choose zone-wide bot checks or category actions with targeted exceptions.
  - `Bot Fight Mode` · `Super Bot Fight Mode` · `Verified bots`
- **[IP Access Rules and account scope](./ip-access/SKILL.md)**
  - Apply an address or ASN action to one site or all sites in an account.
  - `IP Access Rules` · `ASN` · `Allow`
- **[Ray ID lookup and rule-match debugging](./security-events/SKILL.md)**
  - Trace a denial to the security service and rule that produced it.
  - `Security Events` · `Ray ID` · `WAF`
- **[Turnstile widget modes, hostnames and keys](./turnstile/SKILL.md)**
  - Bind a widget to permitted domains and separate public rendering from server validation.
  - `Turnstile` · `Sitekey` · `Siteverify`
- **[Page Shield script inventory and CSP rules](./page-shield/SKILL.md)**
  - Monitor browser-loaded resources and stage Content Security Policy enforcement.
  - `Page Shield` · `Client-side security` · `CSP`

## Platform

- **[Pages Git integration and build output](./pages-git/SKILL.md)**
  - Connect a repository and align the build root, command and publish directory.
  - `Pages` · `Git` · `Build settings`
- **[Preview branches and production rollback](./pages-previews/SKILL.md)**
  - Select branches for previews, protect preview URLs and restore a production deployment.
  - `Pages` · `Preview deployments` · `Rollback`
- **[Worker deployments and version rollback](./worker-deployments/SKILL.md)**
  - Distinguish saved Worker versions, deployed traffic and persistent data.
  - `Workers` · `Deployments` · `Versions`
- **[Worker Routes versus Custom Domains](./worker-routing/SKILL.md)**
  - Intercept selected paths on an existing origin or make a Worker the origin.
  - `Workers` · `Routes` · `Custom Domains`
- **[Worker environment variables and secrets](./worker-secrets/SKILL.md)**
  - Choose visible runtime configuration or a write-only secret and rotate it across versions.
  - `Workers` · `Environment variables` · `Secrets`
- **[KV, R2, D1 and service bindings](./worker-bindings/SKILL.md)**
  - Map runtime names to specific storage resources or another Worker.
  - `Workers` · `Bindings` · `KV` · `R2` · `D1`
- **[Cron Triggers and scheduled events](./cron-triggers/SKILL.md)**
  - Schedule a deployed handler in UTC and inspect its execution history.
  - `Workers` · `Cron Triggers` · `UTC`
- **[R2 bucket objects and public domains](./r2-buckets/SKILL.md)**
  - Upload an object and control public access through a custom domain or development URL.
  - `R2` · `Buckets` · `r2.dev`
- **[R2 CORS policies and browser preflight](./r2-cors/SKILL.md)**
  - Match a browser origin, request method and headers without changing object permissions.
  - `R2` · `CORS` · `Preflight`
- **[R2 S3 credentials and bucket scope](./r2-s3-tokens/SKILL.md)**
  - Issue bucket-scoped S3 keys and select the correct endpoint.
  - `R2` · `S3` · `Access Key ID`
- **[KV namespaces and key-value browsing](./kv-browser/SKILL.md)**
  - Browse stored values, edit a key and account for delayed regional visibility.
  - `Workers KV` · `Namespace` · `KV Pairs`
- **[D1 table inspection and SQL Console](./d1-console/SKILL.md)**
  - Find tables and preview bounded query results in a deployed SQLite database.
  - `D1` · `SQLite` · `Console`

## Zero Trust

- **[Dashboard-managed tunnels and connector tokens](./tunnel-connectors/SKILL.md)**
  - Connect cloudflared to Cloudflare and distinguish connector health from service reachability.
  - `Cloudflare Tunnel` · `cloudflared` · `Connectors`
- **[Published applications and tunnel origin TLS](./tunnel-routes/SKILL.md)**
  - Map a public hostname to a local service and verify the last TLS hop.
  - `Tunnel` · `Public Hostnames` · `No TLS Verify`
- **[Private tunnel routes and split tunneling](./private-routes/SKILL.md)**
  - Route enrolled devices to a private network without publishing a public application.
  - `Zero Trust` · `CIDR` · `Cloudflare One Client`
- **[Self-hosted Access applications and sign-in](./access-apps/SKILL.md)**
  - Protect an exact public hostname with identity checks and a defined session lifetime.
  - `Cloudflare Access` · `Self-hosted` · `OTP`
- **[Access policy logic and precedence](./access-policies/SKILL.md)**
  - Combine Include, Require and Exclude rules and predict the first applicable action.
  - `Access policies` · `IdP` · `Rule groups`
- **[Access service tokens and credential rotation](./service-tokens/SKILL.md)**
  - Authorize non-browser clients with a named credential pair and Service Auth policy.
  - `Access` · `Service Auth` · `Service Tokens`
- **[Passkeys for Access login](./access-passkeys/SKILL.md)**
  - Enable passkey sign-in for Access applications and enroll a device authenticator.
  - `Passkeys` · `WebAuthn` · `Access`
- **[Gateway DNS filtering and resolver logs](./gateway-dns/SKILL.md)**
  - Apply allow or block decisions to DNS queries routed through Gateway.
  - `Gateway` · `DNS filtering` · `Zero Trust`

## Ops

- **[Traffic analytics and origin comparisons](./http-traffic/SKILL.md)**
  - Compare requests, bandwidth, cache behavior and response codes across a shared interval.
  - `Analytics` · `HTTP Traffic` · `Status codes`
- **[Live log tail and stored Worker invocations](./worker-logs/SKILL.md)**
  - Follow new invocations and distinguish streamed events from retained logs.
  - `Workers Logs` · `Live` · `Tail`
- **[1000 prohibited IP and 1016 origin DNS errors](./origin-dns-errors/SKILL.md)**
  - Distinguish a forbidden origin endpoint from an unresolvable upstream hostname.
  - `Error 1000` · `Error 1016` · `Origin DNS`
- **[521 refusal, 522 timeout and 523 unreachable origin](./origin-connectivity/SKILL.md)**
  - Find where the connection failed before changing DNS or SSL settings.
  - `Error 521` · `Error 522` · `Error 523`
- **[520 unexpected responses and 524 timeouts](./origin-responses/SKILL.md)**
  - Separate malformed HTTP from a connected origin that is too slow to respond.
  - `Error 520` · `Error 524` · `Proxy Read Timeout`
- **[525 handshake and 526 certificate failures](./origin-tls-errors/SKILL.md)**
  - Isolate origin TLS negotiation from strict validation of the presented certificate.
  - `Error 525` · `Error 526` · `SNI`
- **[ERR_TOO_MANY_REDIRECTS and conflicting policies](./redirect-loops/SKILL.md)**
  - Identify repeated scheme or hostname changes in a redirect chain.
  - `ERR_TOO_MANY_REDIRECTS` · `Flexible` · `Location`
- **[Scoped user and account API tokens](./api-tokens/SKILL.md)**
  - Constrain a token by permission, resource, source IP and expiry.
  - `API Tokens` · `Global API Key` · `Scopes`
- **[Member invitations and permission policies](./members/SKILL.md)**
  - Grant roles at the appropriate scope and audit overlapping memberships.
  - `Members` · `Roles` · `Permission policies`
- **[Audit log filters and resource history](./audit-logs/SKILL.md)**
  - Identify who changed an account resource and separate direct edits from automated follow-up actions.
  - `Audit Logs` · `Resource History` · `Actor`
- **[Dashboard two-factor authentication and recovery](./account-2fa/SKILL.md)**
  - Enroll TOTP or WebAuthn and preserve a way back into the account.
  - `2FA` · `WebAuthn` · `TOTP` · `Backup codes`
