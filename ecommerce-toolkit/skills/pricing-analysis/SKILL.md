---
name: pricing-analysis
description: "Use when analyzing ecommerce product pricing, margins, and discount strategy."
version: 1.0.0
author: Eugene
license: MIT
metadata:
  hermes:
    tags: [pricing, margins, discounts, ecommerce]
    related_skills: [competitor-analysis, email-campaigns]
---

# Pricing & Margin Analysis

## Overview
Sanity-check a store's pricing: margin math, price positioning vs competitors, psychological pricing, and a discount policy that doesn't train customers to wait for sales.

## When to Use
- "Is my pricing right?"
- Planning a sale/discount campaign

## Workflow

1. **Inputs** — COGS per product (or product category), current prices, shipping cost subsidy, payment processing % (~2.9%+30¢ default), target margin.
2. **Unit economics table** — per product: `price | COGS | fees | shipping net | contribution margin | margin %`. Flag anything under the user's stated floor (default 30% for physical goods).
3. **Positioning** — compare flagship products against competitor-analysis data or quick web checks: premium / parity / value tier. Mismatched positioning + messaging is a red flag to surface.
4. **Psychological structure** — charm pricing ($29 not $30) only where it fits the brand; anchor with a premium variant; check bundle math (bundle should save ~10-15% but raise AOV).
5. **Discount policy** — write rules: which products never discount, max depth (typically ≤20% for margin health), frequency caps, and what's offered instead (free shipping threshold, gift with purchase — protects margin better than % off).
6. **Scenario output** — "a 15% sitewide sale costs X in margin and needs Y volume increase to break even" — compute the actual break-even lift: `lift = d/(m-d)` where d=discount, m=current margin %.

## Common Pitfalls
- Forgetting returns/shrinkage in unit economics (add expected return rate for apparel: 15-25%).
- Discounting bestsellers — discount slow movers and bundles instead.
- Break-even math skipped — every discount recommendation gets its required-lift number.

## Verification Checklist
- [ ] Contribution margin computed after fees AND shipping
- [ ] Every proposed discount has a break-even lift figure
- [ ] Discount policy has explicit never-discount list
