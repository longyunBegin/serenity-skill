# Changelog

## 1.3.0 — 2026-12-03 (longyunBegin fork)

- Added a Grok Bot install path. The runtime package (`SKILL.md`, `LICENSE`,
  `references/`, `assets/`, `examples/`, `agents/`) goes into the user's
  shared Grok Bot skills library, or a Grok Bot is asked to import it from
  this fork. README, maintenance docs, and `scripts/` stay out of the
  runtime package, same as Codex, Claude Code, and Muse.
- Routed public X posts by host. Muse keeps `custom.x_thread` /
  `x_post_fetch`. Grok Bot uses the built-in public X read tools in the
  `x` namespace (`get_posts_by_id`, `search_posts_all`, `get_users_posts`,
  and the other public-read tools). A browser and the Grok Build CLI
  (`grok`) are not the public-post route. Private X features stay out of
  scope. A missing fetch is still stated, then the trackserenity.com
  archive is the labeled fallback.
- Routed Grok Bot live research to `WebSearch` and `WebFetch`, then the
  host browser when a fetch is empty or unusable. Filing and market-data
  sources stay in the market-source playbook.
- No Grok Bot file under `agents/`. Grok Bot reads `SKILL.md` frontmatter;
  `agents/openai.yaml` remains the Codex display adapter and is still
  copied with the runtime package.
- `scripts/validate_skill.py` now checks the runtime package and the
  host-routing markers for Muse and Grok Bot.

## 1.2.0 — 2026-12-03 (longyunBegin fork)

- Default market changed from A-shares to US / Europe; A-shares remain
  available on request.
- Added `references/bottleneck-valuation.md`: condition-based valuation,
  bear/base/bull ranges with no single price target, reverse-check of what
  the current price already assumes, bottleneck quantification table, and
  firm vs non-binding pipeline split.
- Added a Serenity correction checklist (gross-margin claim, "only
  supplier" exaggeration, unverified returns, X retrieval).
- Added X-post retrieval route (`custom.x_thread` / `x_post_fetch`,
  trackserenity.com archive as labeled fallback).
- Expanded the US playbook with small-cap checks (cash runway, dilution,
  liquidity, margin, revenue-recognition restatements) and added a
  Sweden / Frankfurt section (Cision, interim-report PDFs, dual listings,
  no-guidance companies).
- Added Muse installation instructions.
- Thesis template now includes a three-scenario valuation section and a
  pipeline split.

## 1.1.0 — 2026-09-14

- Focused the default workflow on A-share technology and advanced-manufacturing research, while preserving explicit cross-market requests.
- Replaced source-count targets and fixed sector rankings with claim-specific evidence, commercial-stage distinctions and explained research priorities.
- Added dated AI semiconductor and CPO company cases with financial periods, original sources, counterarguments and unresolved questions.
- Replaced the numerical scorecard with the existing research memo template.
- Consolidated Chinese documentation, clarified method attribution, and completed acquisition, installation, invocation and upgrade instructions.

## 1.0.0 — 2026-05-04

- Reworked the Skill around a default deep-research workflow.
- Added source-backed theme scanning, current-data rules, and plain-language output guidance.
- Added research-partner conversation behavior for idea discussion and method training.
- Added market-specific source paths and evidence grading references.
- Updated README.md as the English GitHub entry point and added README.zh-CN.md.
- Added an AI infrastructure value-chain demo.
