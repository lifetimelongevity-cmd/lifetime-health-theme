---
status: snapshot
last_review: 2026-12-12
canonical_for: folder-audit-2026-12-12
---

# Theme folder audit, 2026-12-12

Automated read-only review. Nothing was moved, deleted or edited. Every item below is a suggestion for BJ to decide.

Method: all 159 tracked `.md` files scanned for links and repo paths that no longer resolve; every section, snippet, asset, layout and block checked for references in `templates/`, `sections/*.json`, `config/`, Liquid and JS; tracked files compared by hash for duplicates. Not checked: which templates are actually assigned to products or pages in Shopify, and what is live. A section listed as unused here is unused in the repo's templates only.

## 1. Markdown cleanup needed

**`docs/README.md` (the index) lists five files that do not exist in the repo:**
`geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-product-fact-sheet.md`, `age-dna-evidence-request-pack-2026-07-29.md`.
`age-dna-product-fact-sheet.md` is the worst case: 22 docs cite it as the source of truth for product facts (among them `theme-status.md`, `homepage-copy-v2.md`, `PDP-DNA-UPGRADE/README.md`, `startseite-v2/README.md`). Either the files live outside this repo and the paths need correcting, or they were lost and need restoring. The clone is shallow, so git history here cannot say which.

**Other missing targets in active docs** (106 dead references in 44 files in total, roughly half inside archives where they do not matter):

| Missing | Cited by |
|---|---|
| `docs/limmroth-faktenblatt.md` | `live-pages-map.md`, `briefing-expertenseite-aerzte.md`, `briefing-system1-science-aerzte.md`, `startseite-v2/README.md` |
| `docs/geo-prompt-checkpoint-2026-08-14.md` | `theme-status.md` (TL;DR) |
| `docs/design-governance.md`, `docs/design-components.md` (now in `docs/archive/2026-10-28_regeln-zusammengefuehrt/`) | `theme-status.md` Setup table, `briefing-science-hub.md`, `homepage-blueprint-v2.md` |
| `.cursor/rules/*.mdc` (archived 28.10.) | `briefing-expertenseite-aerzte.md`, `nmn-angebotsarchitektur.md`, `nmn-blog-geo/redaktionsplan.md`, `ueber-lifetime-rebuild-prompt.md`, `lifetime-quiz-spec.md` |
| `docs/svg-src/…`, `docs/hallmarks-of-aging-body.html`, `docs/longevity-guide-illustrations.py`, `docs/cover-hallmarks-of-aging.png`, `_archive/2026-05-08_workspace-cleanup/README.md` | `live-pages-map.md` |
| `templates/product.13_nmn.json` (archived 23.07.) | `nmn-angebotsarchitektur.md`, `nmn-blog-geo/nmn-blog-playbook.md` |
| `templates/product.legacy-13-2-nmn.json`, `sections/lt-collection-register.liquid` | `theme-status.md`, `collection-all-spec.md` |
| `scripts/search_docs.mjs` | `.claude/skills/lt-section/SKILL.md` |
| `_examples/PlumberPowerUpSwiftUI.swift` | `nmn-pdp-umsetzung-status.md` (looks like a stray paste) |
| `docs/cover-genetischer-epigenetischer-test.png`, `docs/cover-nmn-zulassung-eu-verordnungsentwurf.png` | two blog drafts |

**Outdated content:**

- `docs/theme-status.md` is named in `CLAUDE.md` as the answer to "what is live, what waits for a push", but it stopped being maintained. Frontmatter says `last_review: 2026-08-19`, the TL;DR is dated 17.08., the newest log entry is 05.11. Missing: the supplement rollout of 16./17.11., Bildwelt, Pilotpraxis, the bundle page and the menu change of 01.12., and the push of 04.12. The to-do list still carries August GEO items and a "ghost template" that no longer exists.
- `_examples/README.md` still calls itself the north star "für alle Cursor-Builds", points to a "§12-Spec" from the archived design-governance doc, and names its files as `sections/benefits.liquid` (they are under `_examples/sections/`). `CLAUDE.md` sends every new build here, so this one is worth fixing first.
- `docs/nmn-pdp-umsetzung-status.md` (`living`, last review 24.07.) describes an NMN PDP build that `pdp-system.md` says was replaced on 22.10. By its own header it should now be superseded.
- `docs/documentation-system-audit-2026-07-10.md` describes the pre-28.10. rule system (15 dead paths). Archive.
- `docs/archive/README.md` lists four subfolders; there are now also `2026-10-28_regeln-zusammengefuehrt/` and `2026-11-17_pdp-supplement-juli-kette/`.

**Duplicates:** `AGENTS.md` correctly just points to `CLAUDE.md`. No duplicated rule text found outside the archive. `.agents/skills/frontend-design/` and `.claude/skills/frontend-design/` are the same skill twice.

## 2. Documentation gaps

- **Bundle page is undocumented.** `sections/lt-bundle-bau.liquid` and `templates/page.bundle.json` (approved 01.12., menu item added) appear in neither `live-pages-map.md` nor `theme-status.md`. `page.bundle-builder.json` is only named in a list of leftovers.
- **Pilotpraxis pages are undocumented.** `templates/page.pilotpraxis-kardiologie.liquid`, `page.pilotpraxis-orthopaedie.liquid` and `layout/pilotpraxis.liquid` are not in `live-pages-map.md`.
- **`live-pages-map.md` does not cover** the five collection templates, `page.science-hub.json`, `page.nmn.json`, `page.nmn-details.json`, `page.schlafanalyse.json`, `page.dna-lp.json`, `page.dna-lp-pdp.json`, `page.legacy-agedna-landing-termin.json` or the five `02_0x_bundle_*` product templates by file name. The 33 `article.*.json` templates are also not mapped; a single line stating the naming rule would be enough.
- **`live-pages-map.md` header** still presents the verification of 28.07. as its basis. `last_review` says 17.11., but the last full check against live is four and a half months old.
- **No doc explains the scripts.** `scripts/lt-check.mjs` is covered in `CLAUDE.md`; `check-heading-system.js`, `fetch-image.js` and the 17 Python tools under `docs/` have no description of when to run them.
- **Frontmatter is inconsistent.** 97 of 107 docs carry `status`, the newer ones (all `entwurf-*`, `agedna-pdp-*`, `bildwelt`, `bundle-seite`) mostly do not. Many `living` docs have not been reviewed since July or August.
- `CLAUDE.md` itself is consistent with the code I checked (hook in `.claude/settings.json`, `lt-check.mjs`, heading snippet, tokens in `assets/theme.css`).

## 3. Code organization issues

**Sections no template uses: 111 of 249.**

- 74 have no reference anywhere in theme code (about 2.9 MB). Largest group: 20 `ss-*` sections (2.1 MB, Section Store leftovers such as `ss-hero-pro`, `ss-video-slider`, `ss-timeline`, `ss-flexible-tabs`). Then 11 `nmn-pdp-v2-*` plus `nmn-pdp-quality-trust` (the NMN PDP that was replaced on 22.10.), `lt-hp-consultation/footer/loop/problem/supplements`, `lt-lp-authority-block/scarcity-risk/science-evidence/value-stack`, `lt-pdp-a2-aufklaerungs-bruecke`, `lt-pdp-a3-process-press`, `lt-pdp-report-preview`, `lt-pdp-shelf`, `lt-pdp-testimonials`, `lt-pdp-trust-mechanism`, `lt-campaign-hero`, `lt-campaign-stack`, `lt-nad-age-graph`, `lt-page-ai-coach`, `lt-page-dna-basics`, `lt-page-dna-details`, `lt-science-hallmarks`, `lt-wiss-messung`, `crs-guarantee-block`, `crs-knowledge-base`, `crs-social-quotes`, `crs-timeline`, `hero-lifetime-section`, `hero-lifetime-test`, `lifetime-bento`, `lifetime-trustbar`, `longevity-start`, `bekannt-aus`, `result-preview`.
- About 25 more are only mentioned in a CSS file or a comment of another section (for example `lt-pdp-compare`, `lt-pdp-expert`, `lt-pdp-process`, `lt-quote`, `lt-stat-callout`, `lt-hp-journey`, `lt-hp-problem-v2`). Check for shared CSS classes before archiving.
- Keep: `helper-*`, `product-quick-view`, `cart-recommendations`, `main-article*`, `main-blog`, `search`. They are loaded by JS through the Section Rendering API or belong to the base theme.
- Caution: the theme editor can add sections that never reached this repo. Compare against the live theme before archiving anything.

**Snippets with no `render` call (4 of 91):** `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-rating-hero`, `nmn-pdp-subtitle`. Same retired NMN build.

**Assets nothing references (12 of 172, about 830 KB):** `lt-summary-muster-2.jpg` to `-6.jpg`, `app-snps-detail.png`, `science-healthspan-kurve.svg`, `component-collection-tabs.js`, `component-recently-viewed.js`, and by exact file name also `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `lifetime-collection-grid.css` (their stems appear in code, so check whether they are loaded with a size suffix or set in the theme editor).

**Layouts no template selects:** `theme.campaign.liquid`, `theme.pdp-landing.liquid`, `popup.liquid`. `popup` may be base-theme; the other two fit the unused `lt-campaign-*` and `lt-lp-*` sections.

**Block:** `blocks/ai_gen_block_2f90baf.liquid` is used nowhere.

**Dependencies:** `package.json` declares `dotenv` and `lucide-react`. `lucide-react` is used nowhere, and it contradicts the icon rule (Phosphor thin only). `dotenv` is only used by `scripts/fetch-image.js`. `skills-lock.json` pins `ux-design` and `frontend-design` under `.agents/skills/`, a second skills location next to `.claude/skills/`.

**Scripts:** `scripts/check-heading-system.js` is not called by the hook, the skill or any doc. Either wire it into `lt-check.mjs` or archive it.

**Three science SVGs exist twice**, byte-identical, as `assets/science-*.svg` and `snippets/science-svg-*.liquid`. Per `CLAUDE.md` the snippet is the right form; the asset copies are candidates for removal once nothing loads them by URL.

## 4. Files to archive or move

| What | Suggestion |
|---|---|
| `.playwright-mcp/` (21 console logs and page dumps from 02.04., 732 KB, tracked) | Delete from git and add to `.gitignore` |
| `docs/pilotpraxis/img/` (25 files, about 8 MB, byte-identical to `assets/pilotpraxis-*`, incl. a 4.3 MB video and a 1.7 MB PDF) | Keep one copy. If `bauen.py` needs local files, let it read from `assets/` |
| `docs/entwurf-ag1-instrument-serif.woff2`, `docs/pilotpraxis/lt-instrument-serif.woff2` | Copies of `assets/lt-instrument-serif.woff2` |
| 5 docs with `status: superseded` still in `docs/`: `homepage-copy-v2.md`, `homepage-blueprint-v2.md`, `science-copy-v1.1.md`, `science-blueprint-v1.1.md`, `lifetime-quiz-spec.md` | Move to `docs/archive/drafts/` as `docs/README.md` prescribes |
| `docs/documentation-system-audit-2026-07-10.md`, `docs/nmn-pdp-umsetzung-status.md` | Move to `docs/archive/` |
| 27 preview HTML files, 8 cover PNGs, 8 hero images and 14 `entwurf-*-pdp-*` folders at the top level of `docs/` (95 loose files there) | The PDP drafts from 22.10. to 16.11. are built and live per `pdp-system.md`. Move them into one dated folder such as `docs/archive/2026-11_pdp-entwuerfe/`. Covers belong next to their articles in `age-dna-geo/`, `nmn-blog-geo/`, `cluster2-blog/` |
| `docs/blog-cover-generator.py`, `blog-svg-generator.py`, `push-dashboard*.py`, `push-dashboard-*.json` | Tools, not docs. Move to `scripts/` (or `scripts/docs-tools/`) |
| `docs/agedna-pdp-impeccable/` and `docs/agedna-pdp-impeccable-2/` (71 files), `docs/agedna-pdp-v2/` | Finished work packages of the AGE&DNA PDP. Archive together |
| 74 unused sections, 4 snippets, the unused layouts and the `ai_gen` block | After a check against the live theme, move to a new `_archive/2026-12_unused-sections/` with a README, as done on 19.05. and 23.07. |
| `.agents/skills/` plus `skills-lock.json` | Decide on one skills location. `frontend-design` is duplicated in `.claude/skills/` |
| `.cursor/commands.json`, `.cursor/mcp.json` | Fine if Cursor is still used; otherwise remove |

## Suggested order

1. Resolve the missing fact sheet and the other four files in `docs/README.md`.
2. Bring `theme-status.md` up to date or reduce it to what it can honestly keep current.
3. Add bundle page and Pilotpraxis to `live-pages-map.md`.
4. Fix `_examples/README.md`.
5. Untrack `.playwright-mcp/`, drop the duplicate Pilotpraxis media.
6. Archive the retired NMN v2 build and the `ss-*` sections after a live check.
