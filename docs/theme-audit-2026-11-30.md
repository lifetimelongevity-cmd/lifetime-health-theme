---
status: snapshot
date: 2026-11-30
scope: whole repo, read-only audit (nothing moved, deleted or edited)
---

# Theme folder audit, 30.11.2026

Automated housekeeping run. Nothing was changed. Every item below is a suggestion for BJ to accept or drop.

Method: all 159 tracked `.md` files scanned for references to files that no longer exist; every section, snippet and asset checked for a reference from templates, section groups, layouts, other Liquid, JS and CSS; `scripts/lt-check.mjs` and `scripts/check-heading-system.js` run over the full theme.

One caveat for everything under "Code": the repo was compared against the templates in the repo. A section that no template uses can still be placed through the theme editor on a theme whose JSON is not in git. Confirm against live before archiving.

## 1. Markdown cleanup needed

**`docs/theme-status.md` is three weeks behind and its header is three months behind.**
- Front matter says `last_review: 2026-08-19`, the TL;DR is dated 17.08. and is about the GEO-014 checkpoint. The newest log entry is 05.11.2026.
- Not in the log: the Pilotpraxis pages (price 265 €, 27.11.), Black Week and Black Friday pages, and the supplement PDP rollout from 16.11. `CLAUDE.md` names this file as the answer to "what is live, what waits for a push", so right now that question has no reliable answer.
- It points to `docs/geo-prompt-checkpoint-2026-08-14.md`, `docs/design-components.md`, `docs/design-governance.md`, `sections/lt-collection-register.liquid` and `templates/product.legacy-13-2-nmn.json`. None of them exist.

**`docs/README.md` (the index) lists five files that are gone:** `geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-product-fact-sheet.md`, `age-dna-evidence-request-pack-2026-07-29.md`. The fact sheet is the worst one: 12 other docs still cite it as their source (`PDP-DNA-UPGRADE/`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `briefing-science-umbau.md`, `startseite-v2/README.md`, `age-dna-geo/*`). Either it moved to another workspace folder and the links need the new path, or it has to come back.

**Other dead references in active docs**
- `docs/live-pages-map.md`: `page.agedna-ergebnis-dna-1.json`, `lt-collection-register.liquid`, `docs/limmroth-faktenblatt.md`, `docs/hallmarks-of-aging-body.html`, `docs/longevity-guide-illustrations.py`, `_archive/2026-05-08_workspace-cleanup/README.md`.
- `docs/collection-all-spec.md` specifies `sections/lt-collection-register.liquid`, which does not exist. The spec is either unbuilt or superseded.
- `docs/homepage-blueprint-v2.md` and `docs/homepage-copy-v2.md` reference `homepage.json`, `product.13_3_nmn.json`, `product.14_1_test.json` and a `shopify/templates/` path. All gone. Both docs describe a layout that predates the current templates.
- `docs/nmn-angebotsarchitektur.md` and `docs/nmn-blog-geo/nmn-blog-playbook.md` point at `templates/product.13_nmn.json`, archived on 23.07. Live NMN is `product.nmn-pulver.json`.
- `docs/briefing-science-hub.md` and `docs/briefing-system1-science-aerzte.md` cite `docs/design-governance.md`, `docs/limmroth-faktenblatt.md` and a preview HTML that are gone.
- `docs/geo-action-plan.md` and `docs/geo-wettbewerbsanalyse-2026-08-03.md` reference `agents.md` (lower case) and the missing GEO files above.
- `docs/documentation-system-audit-2026-07-10.md` is an older audit whose findings were resolved by the 28.10. rule merge. Ten of its references are dead. Archive.

References to sibling workspace folders (`lifetime-ads/…`, `lifetime-schreibstil/…`, `lifetime-mockups/…`, `lifetime-epigenetik/…`, `lifetime-klaviyo/…`) cannot be checked from this repo and are not counted as broken.

**Duplicates**
- `.agents/skills/frontend-design` is a second copy of `.claude/skills/frontend-design`. `.agents/skills/ux-design` exists only there. `skills-lock.json` tracks both. Keep one location.
- `docs/pilotpraxis/img/` duplicates 24 files that also sit in `assets/` (images, a PDF, `pilotpraxis-vsl-kardio.mp4`). That is most of the 8.5 MB in `docs/pilotpraxis/`.
- `lt-instrument-serif.woff2` exists three times (`assets/`, `docs/entwurf-ag1-instrument-serif.woff2`, `docs/pilotpraxis/`).
- `assets/science-genetik-anlagen.svg`, `science-epigenetik-alter.svg` and `science-healthspan-luecke.svg` are byte-identical to the `snippets/science-svg-*.liquid` versions. The snippet is the form `CLAUDE.md` asks for, so the asset copies are the redundant ones (check for `asset_url` use first).

## 2. Documentation gaps

- **`docs/live-pages-map.md` does not know 72 of 116 JSON templates.** Missing by file name: all 16 supplement PDPs (`product.01_tmg` to `product.12_nad-liposomal-2`), the five bundle templates plus `product.bundle_01_fokus`, `product.lifetime-age-folgetest`, 29 `article.*` templates, five collection templates, and pages such as `page.black-week`, `page.black-friday`, `page.bundle-builder`, `page.kit-builder`, `page.science-hub`, `page.schlafanalyse`, `page.dna-lp`, `page.dna-lp-pdp`. `docs/pdp-system.md` does not name the supplement templates by file either. Rule 1 in `CLAUDE.md` sends every session to this map first.
- **Pilotpraxis is undocumented in the rule set.** `templates/page.pilotpraxis-kardiologie.liquid` and `page.pilotpraxis-orthopaedie.liquid` are the only `.liquid` page templates, they are built from `docs/pilotpraxis/bauen.py`, and neither the map, `pdp-system.md` nor `theme-status.md` mentions them. A session that edits the `.liquid` by hand will be overwritten by the next build.
- **The `/lt-section` skill mentions `scripts/search_docs.mjs`.** It is not in this repo's `scripts/`. From the sentence it probably belongs to the Shopify plugin; say so, or drop the path.
- **`scripts/check-heading-system.js` and `scripts/fetch-image.js` are not mentioned anywhere.** The first one currently fails: `sections/lt-age-test-guide.liquid` still uses the legacy `section-heading` class instead of `crs-heading-stack`. Either wire it into the hook next to `lt-check` or fold its one rule into `lt-check` and delete it.
- **`lt-check` raises 335 false positives on translation keys.** Run over the whole theme, it counts the length of `t:sections…` keys as if they were the label text (for example `sections/video.liquid`). In the hook this only bites when someone edits a Combine base section, but then it blocks with noise. Skipping values that start with `t:` fixes it. The nine real findings are all `presets[].name` over 25 characters in `ss-*` and `featured-collection-tabs-3*` sections, eight of which are unused (see 3).
- **58 of the 95 files at the top level of `docs/` are in no index.** That is fine for dated drafts under the "Arbeitsstände" rule, less fine for undated living files such as `geo-strategy.md`, `wissenschaftsseite-strategie.md`, `nmn-angebotsarchitektur.md`, `pdp-startprompt.md`, `collection-all-spec.md`.

## 3. Code organization issues

**110 of 250 sections are used by no template, section group or layout (3.4 MB of 6.3 MB).**

| Group | Count | Size | Suggestion |
|---|---|---|---|
| `ss-*` (Section Store purchases) | 20 | 2.1 MB | Archive. No `lt-`/`crs-` code refers to them. Eight of them would fail `lt-check`. |
| `lt-pdp-*` not in any PDP | 14 | 210 KB | `a2-aufklaerungs-bruecke`, `a3-process-press`, `app-switch`, `compare`, `expert`, `final-cta`, `ideal-candidate`, `laborwerte`, `mechanism`, `process`, `report-preview`, `shelf`, `testimonials`, `trust-mechanism`. Several are cited in docs as patterns, so check `_examples/README.md` before moving. |
| `lt-hp-*` old homepage | 8 | 138 KB | `consultation`, `footer`, `journey`, `loop`, `problem`, `problem-v2`, `social-proof`, `supplements`. Replaced by `lt-hp-ablauf`, `lt-hp-normbereich`, `lt-hp-stimmen`. Archive. |
| `nmn-pdp-v2-*` plus `nmn-pdp-quality-trust` | 11 | 127 KB | Old NMN chain, superseded by `product.nmn-pulver.json`. Archive together with the three snippets below. |
| `crs-*` | 6 | 98 KB | `expert-quotes`, `feature-grid`, `guarantee-block`, `knowledge-base`, `social-quotes`, `timeline`. Shared building blocks; keep the ones `DESIGN.md` or `_examples/` still present as a pattern, archive the rest. |
| `lt-lp-*` | 4 | 39 KB | `authority-block`, `scarcity-risk`, `science-evidence`, `value-stack`. No doc mentions them. Archive. |
| Other `lt-*` / `lifetime-*` / legacy | about 25 | about 430 KB | `lt-comparison-table`, `lt-nad-age-graph`, `lt-science-hallmarks`, `lt-science-limmroth`, `lt-campaign-hero`, `lt-campaign-stack`, `lt-page-ai-coach`, `lt-page-dna-basics`, `lt-page-dna-details`, `lt-wiss-messung`, `lt-about-mission`, `lt-expert-scope`, `lt-quote`, `lt-stat-callout`, `hero-lifetime-section`, `hero-lifetime-test`, `lifetime-bento`, `lifetime-collection-nav`, `lifetime-trustbar`, `longevity-start`, `bekannt-aus`, `result-preview`, `cta-card-grid`, `collection-description`. |
| Combine base, unused | about 17 | about 300 KB | `before-after`, `flex-cards`, `flex-slideshow`, `image-with-hotspots`, `scrolling-images`, `shop-the-look`, `slideshow-animated`, `testimonials`, `text-columns`, `main-article`, `main-article-comments`, `main-article-navigation`, `main-blog`, `main-list-collections`, `featured-collection-tabs-3`, `search`. Leave in place: they belong to the base theme and keep updates diffable. |
| **Keep, not orphaned** | 7 | | `helper-cart`, `helper-localization-form`, `helper-predictive-search`, `helper-product-item`, `helper-product-variant`, `product-quick-view`, `cart-recommendations` are fetched by JS through the Section Rendering API. |

**Snippets never rendered (3):** `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-subtitle`.

**Assets referenced nowhere in the theme (12, 853 KB):** `app-snps-detail.png`, `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `lt-summary-muster-2.jpg` to `-6.jpg`, `science-healthspan-kurve.svg`, `component-collection-tabs.js`, `component-recently-viewed.js`, `lifetime-collection-grid.css`. Images can also be linked from page content, metafields or emails in the Shopify admin, which this audit cannot see. Check there before removing.

**Dependencies**
- `package.json` declares `lucide-react`. Nothing imports it, and `CLAUDE.md` forbids both frameworks and any icon set other than Phosphor. Remove.
- `dotenv` is used only by `scripts/fetch-image.js`. If that script goes, so does the last dependency, and `package.json` plus `package-lock.json` can go with it.

**Template health:** every JSON template parses, no template references a missing section, and no product template exceeds 25 sections.

## 4. Files to archive or move

| What | Where to |
|---|---|
| `.playwright-mcp/` (21 console logs and page snapshots from 02.04.2026, 732 KB, tracked in git) | Delete and add to `.gitignore`. Pure tool output. |
| `docs/push-dashboard.py`, `push-dashboard-note.py`, `blog-cover-generator.py`, `blog-svg-generator.py` | `scripts/`. They are tools, not documents. The two JSON files they read can stay next to them. |
| `docs/cover-*.png` (8 blog covers), `docs/entwurf-*-hero*.{jpg,webp}` (7 images), `docs/entwurf-ag1-instrument-serif.woff2` | Into a subfolder (`docs/blog-cover/`, the matching `entwurf-…/` folder). The font copy can be deleted. |
| Draft pairs for PDPs that are live now: `entwurf-{astaxanthin,b-komplex,caakg,d3k2,fisetin,hyaluron,kreatin,resveratrol,schlafspray,spermidin,tmg}-pdp-*` and `entwurf-nad-pdp-*` (about 17 MB with their image folders) | `docs/archive/pdp-drafts/`, once BJ confirms the templates are final. |
| `entwurf-2026-10-22*` / `-10-23*` / `-10-26*` / `-10-27*` drafts for homepage, AGE&DNA and NMN, `agedna-pdp-v2/`, `agedna-pdp-impeccable/` (superseded by `-2`), `startseite-v2/` if the homepage is shipped | `docs/archive/drafts/`. |
| `documentation-system-audit-2026-07-10.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `mobile-lp-audit-2026-06-04.md`, `agedna-pdp-distill-2026-08-19.md`, `ueber-lifetime-rebuild-prompt.md` | `docs/archive/` (prompts to `docs/archive/prompts/`). |
| `docs/pilotpraxis/img/` duplicates, `test-video.mp4`, `kardiologie.html` next to `kardiologie-v2.html`, `pilotpraxis.css/js` next to `-v2` | Have `bauen.py` read from `assets/` and drop the copies. Remove v1 if v2 is the one that ships. |
| `.impeccable/critique/*.md` (two critiques from October) | Fine where they are. No action. |
| `.cursor/commands.json`, `.cursor/mcp.json` | Current and consistent with `CLAUDE.md`. No action. |

## Suggested order

1. Bring `docs/theme-status.md` up to date (header, TL;DR, entries since 05.11.). Half an hour, and it restores the one file that says what is live.
2. Add the supplement PDPs, bundles, Black Week and Pilotpraxis to `docs/live-pages-map.md`.
3. Resolve the missing `age-dna-product-fact-sheet.md` and trim `docs/README.md`.
4. One archive commit for the unused sections (`_archive/2026-12-xx_section-cleanup/` with a README, same pattern as the two existing ones), after checking live.
5. Housekeeping: `.playwright-mcp/`, `lucide-react`, duplicate skill folder, draft folders.
