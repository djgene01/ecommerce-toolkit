---
name: security-audit
description: "Use when running a security audit on an ecommerce website or store backend."
version: 1.0.0
author: Eugene
license: MIT
metadata:
  hermes:
    tags: [security, ecommerce, https, headers]
    related_skills: [pci-checklist, checkout-trust-audit]
---

# Ecommerce Website Security Audit

## Overview
Non-invasive security posture check of a public storefront: TLS, security headers, cookie flags, exposed files, and platform-specific risks. Read-only external checks only — never attempt exploitation, brute force, or auth bypass.

## When to Use
- "Audit the security of my store"
- Pre-launch or post-migration checks
- After a scare ("are we vulnerable to X?")

## Hard Rules
- Only check URLs the user owns or explicitly authorizes.
- Passive checks only: headers, public endpoints, certificate info. NO scanning, fuzzing, injection attempts, or login testing.

## Workflow

1. **TLS** — `openssl s_client -connect host:443 -servername host </dev/null 2>/dev/null | openssl x509 -noout -dates -issuer` — expiry within 30 days = warning. Note issuer and protocol version if visible.
2. **Security headers** — `curl -sI <url>` and score each:
   - Strict-Transport-Security (missing = critical)
   - Content-Security-Policy (missing = high)
   - X-Content-Type-Options: nosniff
   - Referrer-Policy, Permissions-Policy
   - Set-Cookie flags: HttpOnly, Secure, SameSite
3. **Platform fingerprint** — identify Shopify/Woo/Magento/custom via headers & HTML meta generators; apply platform checklist (load `references/platform-checks.md` if created).
4. **Common exposures** (HEAD requests only): `.env`, `.git/HEAD`, `wp-config.php.bak`, `/admin` reachable without auth banner, directory listing on `/uploads`.
5. **Checkout integrity** — verify checkout runs over HTTPS, payment fields not on a different unencrypted domain, no card fields in plain HTML forms posted to non-PCI endpoints (PCI SAQ-A stores should use hosted fields/iframes).
6. **Report** — findings table: `severity | finding | evidence (header/URL) | fix`.

Severity scale: Critical / High / Medium / Low / Info.

## Common Pitfalls
- Reporting a missing header on a CDN-fronted site without checking origin config hints — some headers are injected at edge.
- Scaring users about `/admin` being discoverable — that's normal; flag only missing rate-limit/captcha indicators as Low/Info.
- Forgetting to say this is point-in-time and not a penetration test.

## Verification Checklist
- [ ] All checks were passive/read-only
- [ ] Every finding includes raw evidence (actual header line or HTTP status)
- [ ] Disclaimer included: not a substitute for a professional pen test
