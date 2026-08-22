---
name: conversion-review
description: "Use when reviewing an ecommerce page for conversion-rate (CRO) improvements."
version: 1.0.0
author: Eugene
license: MIT
metadata:
  hermes:
    tags: [cro, conversion, ecommerce, ux]
    related_skills: [checkout-trust-audit, product-page-seo]
---

# Conversion Rate Review

## Overview
Heuristic CRO review of a product, category, or landing page against the classic conversion leak points: clarity, trust, friction, urgency, and mobile experience. Produces a prioritized test backlog.

## When to Use
- "Why isn't my store converting?"
- "Review my product page for conversions"

## Framework — the 5 Leaks

1. **Clarity** — can a stranger answer in 5 seconds: what is this, who's it for, what does it cost? Check: headline specificity, price visibility above the fold, jargon.
2. **Trust** — reviews with photos, guarantee/returns visible near CTA, secure-checkout badges, real contact info, brand story. Missing trust near the buy button is the #1 indie-store leak.
3. **Friction** — form field count, guest checkout availability, forced account creation, surprise costs at checkout, page weight (test load with `curl -w '%{time_total}' -o /dev/null -s <url>`).
4. **Urgency/motivation** — stock signals, shipping ETA near CTA ("Order by X, arrives Y"), benefit-driven CTA text ("Get mine" vs "Submit").
5. **Mobile** — CTA reachable with thumb, image zoom, sticky add-to-cart, no layout shift on load.

## Workflow
1. Fetch the page (and checkout flow description from user — never enter real payment details anywhere).
2. Score each of the 5 leaks 1-10 with specific evidence from the page.
3. Produce test backlog table: `hypothesis | change | leak addressed | expected impact | test type (A/B or just-do-it)`. Just-do-it for obvious fixes (missing trust badges); A/B for subjective ones (CTA copy).
4. Cap at 10 items, ranked. One metric to watch per test.

## Common Pitfalls
- Recommending popups/urgency timers everywhere — dark patterns erode trust for considered purchases.
- Opinions without page evidence — every finding cites what's actually on the page.
- Ignoring traffic source fit — a page converting cold paid traffic has different leaks than email traffic; ask where traffic comes from.

## Verification Checklist
- [ ] All 5 leaks scored with page evidence
- [ ] Backlog ≤10 items, each with one success metric
- [ ] No recommendation requires touching real checkout with payment info
