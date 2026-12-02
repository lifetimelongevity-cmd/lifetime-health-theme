---
status: snapshot
date: 2026-12-02
scope: whole repo, read-only audit (nothing moved, deleted or edited)
---

# Theme folder audit, 02.12.2026

Automated housekeeping run. Nothing was changed. Every item is a suggestion for BJ to accept or drop.

**Short version:** the folder is not clean, and almost nothing has changed since the audit of 30.11. Every finding from that report is still open. This is the 21st audit report since July, each on its own unmerged branch, and none of the punch lists has been worked through. The six items under "Do these first" cover most of the value.

Method: all 159 tracked `.md` files scanned for references to files that do not exist (full git history fetched to tell "deleted" from "never committed"); every section, snippet, block and asset checked for a reference from templates, section groups, layouts, other Liquid, JS and CSS; `scripts/lt-check.mjs` run on the files changed since 30.11., `scripts/check-heading-system.js` run on the whole theme.

Caveat for everything under "Code": the comparison is against the templates in git. A section no template uses can still be placed through the theme editor on a theme whose JSON is not in git. Confirm against live before archiving.

## Do these first

1. **Update `docs/theme-status.md`.** Header says `last_review: 2026-08-19`, the TL;DR is dated 17.08., the newest log entry is 05.11. Missing: supplement PDP rollout (16.11.), Pilotpraxis pages, Black Week and its removal (01.12.), the new bundle page (01.12.). `CLAUDE.md` names this file as the answer to "what is live, what waits for a push".
2. **Add the bundle page and Pilotpraxis to `docs/live-pages-map.md`.** `templates/page.bundle.json` with `sections/lt-bundle-bau.liquid` (new on 01.12.) appears in no canonical doc.
3. **Find `age-dna-product-fact-sheet.md`.** 19 docs cite it as their evidence source. It has never been committed to this repo (checked across all 1,270 commits), so it lives only on a local machine or in another workspace folder.
4. **Decide on the 111 unused sections** (table in section 3), in one archive commit.
5. **Delete `.playwright-mcp/`, drop `lucide-react`, remove the duplicate skill folder.**
6. **Delete the 20 old audit branches** `claude/cool-cray-*` on the remote (list in section 4), and decide whether this routine should keep writing a new file each run.

## New since 30.11.

- **Black Week is removed cleanly.** `lt-black-week`, `lt-bf-bundle`, five `lt-bw-*`/`lt-bfb-*` snippets and both page templates are gone. No functional reference is left in sections, snippets, templates, layout, assets or config. Only four code comments still mention it, which is fine as history.
- **New bundle page is consistent in code, missing in docs.** `page.bundle.json`, `lt-bundle-bau`, `lt-bundle-nav`, `lt-bdl-icon` are all wired up, and `lt-check` reports no findings on them. `docs/live-pages-map.md`, `docs/pdp-system.md` and `docs/theme-status.md` do not mention them. The build inputs sit in `docs/bundle-seite/`.
- **`docs/README.md` index** has no entry for `bundle-seite/`, `pilotpraxis/`, `startseite-v2/` or `bildwelt-2026-11-16/`.

## 1. Markdown cleanup needed

**Stale**
- `docs/theme-status.md`: see above. It also points to five files that do not exist: `docs/geo-prompt-checkpoint-2026-08-14.md`, `docs/design-components.md`, `docs/design-governance.md` (both now under `docs/archive/2026-10-28_regeln-zusammengefuehrt/`), `sections/lt-collection-register.liquid`, `templates/product.legacy-13-2-nmn.json`.
- Marked `living` but not reviewed for four months or more: `section-heading-stack.md` (08.05.), `lifetime-quiz-shopify-setup.md` (12.05.), `lifetime-doctor-quiz-spec.md` (19.05.), `nmn-pdp-evidence-base.md` (16.06.), `blog-design-best-practices.md` (06.07.), `geo-strategy.md` (08.07.), `nmn-angebotsarchitektur.md` (23.07.), `nmn-pdp-umsetzung-status.md` (24.07.), `geo-action-plan.md` (03.08.). Either review or set to `snapshot`.
- `_examples/README.md` still opens with "Nordstern für alle Cursor-Builds" and a "§12-Spec". Both refer to the rule set that was archived on 28.10. `DESIGN.md`, `PRODUCT.md` and this README have no front matter, although `theme-status.md` says the convention is rolled out everywhere.

**Broken references in active docs**
- `docs/README.md` lists five files that were never committed: `geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-product-fact-sheet.md`, `age-dna-evidence-request-pack-2026-07-29.md`.
- `docs/live-pages-map.md`: `page.agedna-ergebnis-dna-1.json` (archived), `lt-collection-register.liquid` (deleted 19.08., commit `7afb69b`), `docs/limmroth-faktenblatt.md`, `docs/hallmarks-of-aging-body.html`, `docs/longevity-guide-illustrations.py`, `_archive/2026-05-08_workspace-cleanup/README.md`.
- `docs/collection-all-spec.md` (marked `living`) specifies `lt-collection-register.liquid`, which was dropped the day it was built. The spec is superseded.
- `docs/startseite-v2/README.md` names seven build files that are not in the folder: `baue-index.py`, `startseite.html`, `bedienung.mjs`, `vergleich.mjs`, `upload-bilder.py`, `upload-ziele.json`. The folder holds only the README, images and `upload-ergebnis.json`, so the build cannot be repeated from git.
- `docs/homepage-blueprint-v2.md`, `homepage-copy-v2.md`: `homepage.json`, `product.13_3_nmn.json`, `product.14_1_test.json`, `shopify/templates/…`. Both are already marked `superseded`. Archive.
- `docs/nmn-angebotsarchitektur.md`, `docs/nmn-blog-geo/nmn-blog-playbook.md`: `templates/product.13_nmn.json`. Live NMN is `product.nmn-pulver.json`.
- `docs/briefing-science-hub.md`, `briefing-system1-science-aerzte.md`, `briefing-expertenseite-aerzte.md`: `docs/design-governance.md`, `docs/limmroth-faktenblatt.md`, `docs/system1-preview-science-aerzte.html`.
- `docs/geo-action-plan.md`, `geo-wettbewerbsanalyse-2026-08-03.md`: `agents.md` (lower case) plus the missing GEO files.
- `.claude/skills/lt-section/SKILL.md` mentions `scripts/search_docs.mjs`, which belongs to the Shopify plugin, not to this repo's `scripts/`.

References into sibling workspace folders (`lifetime-ads/`, `lifetime-schreibstil/`, `lifetime-mockups/`, `lifetime-epigenetik/`, `lifetime-klaviyo/`, `lifetime-produktdetails/`) cannot be checked from this repo and are not counted.

**Duplicates**
- `.claude/skills/frontend-design` is a symlink to `.agents/skills/frontend-design`. `.agents/skills/ux-design` has no counterpart. Keep one location.
- `docs/pilotpraxis/img/` duplicates 24 files in `assets/` byte for byte, including the 4.3 MB video and the 1.7 MB PDF.
- `lt-instrument-serif.woff2` exists three times (`assets/`, `docs/entwurf-ag1-instrument-serif.woff2`, `docs/pilotpraxis/`).
- `assets/science-genetik-anlagen.svg`, `science-epigenetik-alter.svg`, `science-healthspan-luecke.svg` are identical to `snippets/science-svg-*.liquid`. The snippet is the form `CLAUDE.md` asks for.

## 2. Documentation gaps

- **`docs/live-pages-map.md` covers well under half of the 117 JSON templates.** Not named: the supplement PDPs (`product.01_tmg` to `product.12_nad-liposomal-2`; `pdp-system.md` lists them by suffix only), five bundle product templates plus `product.bundle_01_fokus`, 29 `article.*` templates, five collection templates, and `page.bundle`, `page.science-hub`, `page.dna-lp`, `page.dna-lp-pdp`. Rule 1 in `CLAUDE.md` sends every session to this map.
- **Pilotpraxis is undocumented.** `page.pilotpraxis-kardiologie.liquid` and `-orthopaedie.liquid` are generated by `docs/pilotpraxis/bauen.py` and use their own `layout/pilotpraxis.liquid`. No canonical doc says so. A hand edit to the `.liquid` is lost on the next build.
- **`scripts/check-heading-system.js` is wired into nothing and currently fails:** `sections/lt-age-test-guide.liquid` uses the legacy `section-heading` class. Fold its one rule into `lt-check` or add it to the hook.
- **`scripts/fetch-image.js`** (Unsplash download, needs `UNSPLASH_ACCESS_KEY`) is mentioned only in an archived doc.
- **`lt-check` false positives** on `t:` translation keys in Combine base sections, reported on 30.11., still apply.

## 3. Code organization issues

**111 of 249 sections are used by no template, section group or layout.** Seven more look unused but are fetched by JS through the Section Rendering API and must stay: `helper-cart`, `helper-localization-form`, `helper-predictive-search`, `helper-product-item`, `helper-product-variant`, `product-quick-view`, `cart-recommendations`.

| Group | Count | Suggestion |
|---|---|---|
| `ss-*` (Section Store) | 20 | Archive. |
| `lt-pdp-*` in no PDP | 14 | `a2-aufklaerungs-bruecke`, `a3-process-press`, `app-switch`, `compare`, `expert`, `final-cta`, `ideal-candidate`, `laborwerte`, `mechanism`, `process`, `report-preview`, `shelf`, `testimonials`, `trust-mechanism`. Check `_examples/README.md` first, some are cited as patterns. |
| `nmn-pdp-v2-*`, `nmn-pdp-quality-trust` | 11 | Old NMN chain. Archive with the three snippets below. |
| `lt-hp-*` old homepage | 8 | `consultation`, `footer`, `journey`, `loop`, `problem`, `problem-v2`, `social-proof`, `supplements`. Archive. |
| `crs-*` | 6 | `expert-quotes`, `feature-grid`, `guarantee-block`, `knowledge-base`, `social-quotes`, `timeline`. Keep what `DESIGN.md` still shows as a pattern. |
| `lt-lp-*` | 4 | `authority-block`, `scarcity-risk`, `science-evidence`, `value-stack`. Archive. |
| Other `lt-*`, `lifetime-*`, legacy | about 25 | Among them `lt-comparison-table`, `lt-nad-age-graph`, `lt-science-hallmarks`, `lt-science-limmroth`, `lt-campaign-hero`, `lt-campaign-stack`, `lt-page-*`, `hero-lifetime-*`, `lifetime-bento`, `longevity-start`, `bekannt-aus`, `result-preview`. |
| Combine base | about 17 | Leave in place so theme updates stay diffable. |

**Snippets never rendered (3):** `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-subtitle`.

**Block never referenced (1):** `blocks/ai_gen_block_2f90baf.liquid`.

**Assets referenced nowhere in theme code (12, 853 KB):** `lt-summary-muster-2.jpg` to `-6.jpg`, `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `app-snps-detail.png`, `science-healthspan-kurve.svg`, `component-collection-tabs.js`, `component-recently-viewed.js`, `lifetime-collection-grid.css`. Images may still be linked from page content, metafields or emails in the Shopify admin. Check there first.

**Dependencies:** `package.json` declares `lucide-react`, which nothing imports and which contradicts the Phosphor-only rule. `dotenv` is used only by `scripts/fetch-image.js`. If that script goes, `package.json` and `package-lock.json` can go too.

**Template health:** all JSON templates parse, none references a missing section, no product template exceeds 25 sections.

## 4. Files to archive or move

| What | Where to |
|---|---|
| 20 remote branches `claude/cool-cray-*` from earlier audit runs (28.07. to 30.11.), each holding one report file, none merged | Delete on the remote. Keep at most the latest report. |
| `.playwright-mcp/` (21 logs and snapshots from 02.04., 732 KB, tracked) | Delete, add to `.gitignore`. |
| `docs/push-dashboard.py`, `push-dashboard-note.py`, `blog-cover-generator.py`, `blog-svg-generator.py` | `scripts/`, with the two JSON files they read. |
| `docs/cover-*.png` (8), `docs/entwurf-*-hero*.{jpg,webp}` (7), `docs/entwurf-ag1-instrument-serif.woff2` | Into subfolders. Delete the font copy. |
| PDP drafts for pages that are live: `entwurf-{astaxanthin,b-komplex,caakg,d3k2,fisetin,hyaluron,kreatin,resveratrol,schlafspray,spermidin,tmg}-pdp-*`, `entwurf-nad-pdp-*` with their image folders | `docs/archive/pdp-drafts/`. Exception: `pdp-startprompt.md` names the TMG, Resveratrol and D3K2 drafts as build templates. Keep those three or update the prompt. |
| October drafts (`entwurf-2026-10-22*` to `-10-27*`), `agedna-pdp-v2/`, `agedna-pdp-impeccable/` (superseded by `-2`) | `docs/archive/drafts/`. |
| `documentation-system-audit-2026-07-10.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `science-blueprint-v1.1.md`, `science-copy-v1.1.md`, `lifetime-quiz-spec.md` (all `superseded` or resolved), `collection-all-spec.md`, `ueber-lifetime-rebuild-prompt.md` | `docs/archive/`. |
| `docs/pilotpraxis/img/` duplicates, `test-video.mp4`, `kardiologie.html` next to `kardiologie-v2.html`, `pilotpraxis.css/js` next to `-v2` | Have `bauen.py` read from `assets/`, drop the copies and v1. |
| `.impeccable/critique/`, `.cursor/` | Current. No action. |
