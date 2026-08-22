<div align="center">

# 🛒 Ecommerce Growth Toolkit

### 11 battle-tested skills that turn your Hermes Agent into an ecommerce consultant

[![Plugin](https://img.shields.io/badge/Hermes-Agent_Plugin-blueviolet)](https://github.com/NousResearch/hermes-agent)
[![Version](https://img.shields.io/badge/version-1.0.0-green)]()
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-11-orange)](#-the-skill-stack)

*SEO audits · Security scanning · Keyword research · CRO · Pricing · Email marketing — all in one plugin pack*

</div>

---

## ✨ Why This Exists

If you run an online store, you're paying agencies hundreds (or thousands) a month for reports that follow the same checklist every time:

> "Your titles are too long. Add trust badges. Your checkout has friction."

**This pack teaches your AI agent to do that work itself** — with the same checklists, severity scales, and prioritized action plans a consultant would use, but in seconds and for free.

Every skill is built on hard-won ecommerce fundamentals:

- 🔍 **Evidence-based** — every finding cites what's actually on your page, not generic advice
- 📊 **Prioritized output** — Impact × Effort rankings, not laundry lists
- 🛡️ **Safe by design** — the security audit is strictly passive; no exploitation, ever
- 🚫 **No fabricated data** — search volumes and metrics are labeled as estimates, never invented

## 📦 The Skill Stack

| # | Skill | What You Get |
|---|-------|--------------|
| 1 | 🔐 **security-audit** | TLS & security-header scoring, platform-specific checks, exposed-file detection, severity-rated findings table |
| 2 | 📈 **seo-report** | Full technical + on-page audit with scorecard (/100), evidence-cited findings, ranked 30-day action plan |
| 3 | 🔑 **keyword-research** | Intent-classified keyword maps → page-type mapping, long-tail quick wins, cannibalization flags |
| 4 | 🏷️ **product-page-seo** | Before/after title & meta diffs, Product JSON-LD schema, image alt/filename guidance |
| 5 | 🕵️ **competitor-analysis** | Competitor profiles, gap matrix, differentiation playbook (gaps to exploit, not things to copy) |
| 6 | 💰 **conversion-review** | The 5 conversion leaks scored with page evidence → ≤10-item test backlog with success metrics |
| 7 | ✍️ **product-description-writer** | Voice-of-customer copy with objection handling, benefit bullets, SEO-safe short variants |
| 8 | 🛒 **checkout-trust-audit** | Cart-to-purchase path audit, guest-checkout/friction checks, <1-day quick wins list |
| 9 | 💵 **pricing-analysis** | Contribution margin after fees *and* shipping, break-even discount-lift math, discount policy rules |
| 10 | 📧 **email-campaigns** | 5-stage lifecycle flow stack (welcome → winback), campaign copy with A/B subject lines, compliance checks |
| 11 | ⚡ **site-performance-check** | Core Web Vitals proxies via curl, third-party script bloat inventory, platform-filtered fixes |

## 🚀 Installation

### Option A — Install from this repo (recommended)

```bash
hermes plugins install djgene01/ecommerce-toolkit --enable
```

### Option B — Manual install

```bash
# Clone into your Hermes plugins directory
git clone https://github.com/djgene01/ecommerce-toolkit.git "$HERMES_HOME/plugins/ecommerce-toolkit"

# Or download and extract the zip there
hermes plugins enable ecommerce-toolkit
```

> **Windows note:** `$HERMES_HOME` is typically `%LOCALAPPDATA%\hermes` (e.g. `C:\Users\you\AppData\Local\hermes`).

Then start a new session and load any skill:

```
skill_view("ecommerce-toolkit:seo-report")
```

## 💬 Usage Examples

Just ask your agent naturally — skills auto-trigger or load by name:

```
"Run a full SEO report on mystore.com"
"Audit my store's security — I'm on Shopify"
"Find keywords for my handmade leather wallets store"
"Why is my product page not converting? Review it for CRO."
"Is my pricing healthy? COGS is $14, I sell at $39"
"Write an abandoned-cart email sequence for my store"
"My Shopify store feels slow — check the performance"
```

Or explicitly:

```
Use the ecommerce-toolkit:checkout-trust-audit skill on my checkout flow
```

## 🔌 OpenAI / Agent Plugins v1 Format

This pack also ships as a portable **Agent Plugins v1.0.0** package (with `plugin.json`) for any compatible agent — see the [`portable/`](portable/) folder or download `ecommerce-growth-toolkit-openai-1.0.0.zip` from the [releases page](https://github.com/djgene01/ecommerce-toolkit/releases).

| Format | Manifest | Install target |
|---|---|---|
| Hermes native | `plugin.yaml` | `~/.hermes/plugins/` |
| Portable / OpenAI-compatible | `plugin.json` | Any Agent Plugins v1 loader |

## 🧠 How It Works Under the Hood

Each skill is a structured SKILL.md containing:

- **Trigger conditions** — when the agent should reach for it
- **Numbered workflow** — exact steps with real commands (`curl`, `openssl`) and completion criteria
- **Common pitfalls** — the mistakes junior consultants make (thin manufacturer copy, discounting bestsellers, homepage-only testing)
- **Verification checklists** — the agent must prove the work is done before reporting back

The plugin registers all 11 skills under one namespace (`ecommerce-toolkit:*`), so nothing pollutes your global skill list.

## 🗺️ Roadmap

- [ ] `ad-copy-audit` — Google/Meta ad quality-score checklist
- [ ] `inventory-forecast` — reorder-point math from sales velocity
- [ ] `review-mining` — extract objections & feature requests from product reviews
- [ ] Platform deep-dives — Shopify app bloat profiles, Woo plugin conflicts
- [ ] HTML report templates for client-facing deliverables

PRs welcome! Adding a skill = one folder + one SKILL.md following the existing pattern.

## 🤝 Contributing

1. Fork it
2. Create a skill folder: `skills/<your-skill>/SKILL.md` with valid Hermes frontmatter (`name`, `description`)
3. Follow the peer structure: Overview → When to Use → Workflow with completion criteria → Common Pitfalls → Verification Checklist
4. Open a PR

## 📜 License

MIT — use it, fork it, ship client reports from it.

<div align="center">

**Built for [Hermes Agent](https://github.com/NousResearch/hermes-agent)** — the self-improving AI agent.

⭐ Star this repo if it saved you a consulting invoice.

</div>
