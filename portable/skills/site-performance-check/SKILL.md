---
name: site-performance-check
description: "Use when checking an ecommerce site's speed, Core Web Vitals, and mobile performance."
version: 1.0.0
author: Eugene
license: MIT
metadata:
  hermes:
    tags: [performance, speed, web-vitals, ecommerce]
    related_skills: [seo-report, conversion-review]
---

# Site Performance & Core Web Vitals Check

## Overview
Measure and interpret page speed for a store — speed directly taxes both SEO rankings and conversion (every extra second of load costs measurable conversion).

## When to Use
- "My store is slow"
- Part of a full SEO report's technical section

## Workflow

1. **Measure without heavy tooling first**:
   ```bash
   curl -o /dev/null -s -w 'DNS:%{time_namelookup} TTFB:%{time_starttransfer} Total:%{time_total} Size:%{size_download}\n' <url>
   ```
   Run 3x; discard the first (cold cache). TTFB >800ms = server/CDN problem.
2. **Page weight breakdown** — fetch HTML, count `<img>` tags, check for lazy loading (`loading="lazy"`), WebP/AVIF usage, render-blocking scripts in `<head>` without `defer`/`async`.
3. **Interpret against thresholds** (lab approximations of CWV):
   - LCP proxy: TTFB + hero image size — target <2.5s total feel
   - CLS risk: images without width/height attributes = layout shift
   - INP risk: heavy third-party scripts (chat widgets, trackers) — count them
4. **Ecommerce-specific checks**: homepage AND one product page AND one category page (they have very different profiles); app/widget bloat on Shopify (count distinct third-party script hosts).
5. **Report** — table: `page | TTFB | total | #imgs | lazy? | modern-format? | blocking scripts | 3rd-party hosts`. Then fixes ranked: CDN/caching → image optimization → defer JS → trim apps/widgets.

## Common Pitfalls
- Testing only the homepage — product pages with review widgets are usually slower.
- One curl run reported as truth — network jitter lies; always take the median of 3.
- Recommending code-level fixes the platform doesn't allow (hosted Shopify can't rewrite server config) — match fixes to platform constraints.

## Verification Checklist
- [ ] ≥3 pages tested, each measured 3x with median reported
- [ ] Third-party script inventory included
- [ ] Fixes filtered by what the user's platform actually permits
