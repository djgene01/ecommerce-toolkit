---
name: checkout-trust-audit
description: "Use when auditing a store's checkout flow for trust signals and cart-abandonment risks."
version: 1.0.0
author: Eugene
license: MIT
metadata:
  hermes:
    tags: [checkout, cart, trust, ecommerce]
    related_skills: [security-audit, conversion-review]
---

# Checkout & Cart Trust Audit

## Overview
Review the cart-to-purchase path for the trust gaps and friction that cause abandonment. ~70% of carts are abandoned; most fixes here are cheap and high-impact.

## When to Use
- "Why do people abandon their carts?"
- Pre-launch checkout review

## Workflow

1. **Map the flow** — ask user to describe/walk through: cart → checkout steps → confirmation. Number of steps and fields at each stage.
2. **Checklist audit** (verify each on the actual site where visible):
   - Guest checkout available (forced account creation = top abandoner)
   - Total cost visible early; shipping/taxes shown before final step
   - Payment method variety (cards + at least one wallet: PayPal/Apple Pay/etc.)
   - Trust markers at payment step: secure badge, lock icon + HTTPS, refund policy link
   - Error handling: inline field validation vs page-reload errors
   - Mobile: numeric keypad for card fields, autofill support
3. **Recovery loop** — does the store have: abandoned-cart email capability, exit-intent offer, saved carts for logged-in users? Note as roadmap items.
4. **Report** — table `stage | issue | evidence | severity | fix`. Then a "quick wins" list of fixes implementable in <1 day.

## Hard Rules
- Never enter real or test payment details into anyone's live store. Audit from what's publicly visible plus the user's description/screenshots.

## Common Pitfalls
- Auditing only the product page — abandonment happens in the last 3 clicks.
- Recommending every trust badge ever invented — 2-3 relevant ones beat badge soup.
- Assuming a platform's defaults are optimal (Shopify's default checkout is good; many themes still hide shipping costs late).

## Verification Checklist
- [ ] Every checkout stage covered, not just cart
- [ ] No live payment testing performed
- [ ] Quick-wins list separated from strategic fixes
