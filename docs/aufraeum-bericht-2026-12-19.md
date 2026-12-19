---
status: snapshot
last_review: 2026-12-19
canonical_for: Aufräum-Audit des Theme-Ordners (Routine „Shopify-code-cleaner“)
---

# Aufräum-Bericht 19.12.2026

Automatischer Lauf, nur gelesen, nichts verschoben oder gelöscht. Stand: `main` bei `27e3b4a` (Theme-Push 04.12.2026). Der Clone ist flach (50 Commits). „Fehlt im Repo“ heißt daher nur: nicht eingecheckt, die Datei kann lokal auf BJs Mac liegen.

## 1. Markdown-Aufräumen

**Tote Verweise in aktiven Docs**

| Datei | Verweist auf (fehlt im Repo) |
|---|---|
| `docs/README.md` (Tabelle „Active Supporting Docs“) | `geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-product-fact-sheet.md`, `age-dna-evidence-request-pack-2026-07-29.md` |
| `docs/live-pages-map.md` | `docs/svg-src/` (inkl. `hallmarks-zwoelf-gruppen.svg`, `longevity-guide/`), `docs/hallmarks-of-aging-body.html`, `docs/longevity-guide-illustrations.py`, `docs/limmroth-faktenblatt.md`, `docs/cover-hallmarks-of-aging.png`, `_archive/2026-05-08_workspace-cleanup/README.md` |
| `docs/theme-status.md` | `docs/design-governance.md`, `docs/design-components.md` (Zeile 119, als aktuelle Design-Quelle genannt), `docs/geo-prompt-checkpoint-2026-08-14.md`, `docs/age-dna-product-fact-sheet.md`, `templates/product.legacy-13-2-nmn.json` (offener Punkt 9, Datei gibt es nicht mehr, Punkt kann zu) |
| `docs/PDP-DNA-UPGRADE/README.md` | `docs/age-dna-product-fact-sheet.md` |
| `.claude/skills/lt-section/SKILL.md:22` | `scripts/search_docs.mjs` (gehört zum Shopify-Plugin, nicht zum Theme; Pfad missverständlich) |
| `docs/science-blueprint-v1.1.md` | absolute Mac-Pfade `/Users/…/lifetime-health-theme/…` (Ziele existieren, Links funktionieren nur lokal) |

**Abgelöste Docs noch im `docs/`-Root** (`status: superseded`, gehören nach `docs/archive/`):
`lifetime-quiz-spec.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `science-blueprint-v1.1.md`, `science-copy-v1.1.md`.
`docs/README.md` führt `lifetime-quiz-spec.md` trotzdem unter „Active Supporting Docs“.

**Doppelungen/Überschneidungen:** vier Science-Briefings (`briefing-science-hub.md`, `briefing-science-umbau.md`, `briefing-system1-science-aerzte.md`, `briefing-expertenseite-aerzte.md`, alle Snapshots Juli) plus `wissenschaftsseite-strategie.md`. Kandidaten für einen gemeinsamen Archiv-Ordner.

## 2. Doku-Lücken

- **`docs/theme-status.md`** (laut CLAUDE.md die Quelle für „Was ist live?“): Frontmatter `last_review: 2026-08-19`, Datei zuletzt am 19.11. geändert. Fehlt: Bundle-Baukasten (`sections/lt-bundle-bau.liquid` in `page.bundle.json`, von BJ am 01.12. abgenommen) und der Push vom 04.12. (drei neue NMN-Artikel-Templates `article.nmn-efsa-gutachten`, `article.nmn-forschung-2026`, `article.nmn-preis-pro-gramm`, Änderung an `page.nmn-deutschland.json`).
- **`docs/live-pages-map.md`**: `/pages/bundle` und die drei neuen NMN-Artikel fehlen. Der Text spricht noch von „acht NMN-Artikeln“ und „23 Artikeln“.
- **`docs/section-heading-stack.md`**: `last_review: 2026-05-08`, CLAUDE.md verweist dort für Details hin. Gegen den aktuellen Snippet prüfen.
- **`DESIGN.md`, `PRODUCT.md`**: ohne Frontmatter (`status`/`last_review`), anders als alle anderen geführten Docs.
- **Weitere „living“-Docs ohne Review seit über 3 Monaten:** `lifetime-quiz-shopify-setup.md` (05/12), `lifetime-doctor-quiz-spec.md` (05/19), `nmn-pdp-evidence-base.md` (06/16), `geo-strategy.md` (07/08), `nmn-angebotsarchitektur.md`, `nmn-pdp-umsetzung-status.md` (07/23–24), `geo-action-plan.md` (08/03), `collection-all-spec.md` (08/19), `wissenschaftsseite-strategie.md` (08/31). Entweder Review oder auf `snapshot` setzen.

## 3. Code-Organisation

**Prüfskripte**
- `scripts/lt-check.mjs` über alle Dateien: 381 Befunde, davon **372 Fehlalarme**: Es misst `t:sections.…`-Übersetzungsschlüssel als Schema-Namen (z. B. `announcement-bar`, `customers-*`). Die übrigen 9 betreffen nur Section-Store-Sections (`ss-*`, `featured-collection-tabs-3*`, Preset-Namen über 25 Zeichen). Empfehlung: `t:`-Werte im Checker überspringen, sonst geht ein echter Befund im Rauschen unter.
- `scripts/check-heading-system.js` schlägt fehl: `sections/lt-age-test-guide.liquid` nutzt die alte Klasse `section-heading` statt `crs-heading-stack`. Das Skript hängt an keinem Hook und wird in keinem Doc erwähnt.
- `scripts/fetch-image.js` (Unsplash-Download) wird nirgends dokumentiert, ist aber der einzige Nutzer von `dotenv`.

**Abhängigkeiten:** `package.json` führt `lucide-react`, im Theme wird es nirgends importiert (Liquid-Theme, Icon-Regel ist Phosphor). Kann raus.

**Nicht referenzierte Sections (in keinem Template, keiner Section-Gruppe, keinem Layout):** 110 von 253. Combine-Kern (`helper-*`, `main-*`, `search`, `cart-recommendations`, `product-quick-view` usw.) bleibt. Echte Kandidaten:
- `nmn-pdp-v2-*` (10) plus `nmn-pdp-quality-trust`, dazu die Snippets `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-subtitle` (nirgends gerendert). NMN-PDP läuft über `product.nmn-pulver.json`.
- 40 `lt-*`-Sections, u. a. `lt-hp-*` (8), `lt-lp-*` (4), `lt-pdp-*` (16, z. B. `lt-pdp-compare`, `lt-pdp-expert`, `lt-pdp-final-cta`), `lt-page-*` (3), `lt-campaign-*`, `lt-science-hallmarks`, `lt-science-limmroth`, `lt-wiss-messung`, `lt-quote`, `lt-stat-callout`, `lt-comparison-table`.
- 6 `crs-*`: `crs-expert-quotes`, `crs-feature-grid`, `crs-guarantee-block`, `crs-knowledge-base`, `crs-social-quotes`, `crs-timeline`.
- Alte Eigenbauten: `bekannt-aus`, `hero-lifetime-section`, `hero-lifetime-test`, `lifetime-bento`, `lifetime-collection-nav`, `lifetime-trustbar`, `longevity-start`, `result-preview`, `cta-card-grid`.
- 21 Section-Store-Sections (`ss-*`, `featured-collection-tabs-3`), teils als Preset-Duplikate mit Hash-Suffix (`ss-hero-pro` + `ss-hero-pro-b6628d`, `ss-flexible-tabs` + `-68bfcf`).
- Block `blocks/ai_gen_block_2f90baf.liquid` (KI-generiert, nirgends genutzt).

Vor dem Archivieren: Der Theme-Editor kann live Sections nutzen, die im Repo-Template noch nicht stehen. Daher je Kandidat im Live-Theme gegenprüfen (Shopify-MCP), dann nach `_archive/<datum>_section-cleanup/` verschieben.

**Nicht referenzierte Assets (9):** `app-snps-detail.png`, `component-collection-tabs.js`, `component-recently-viewed.js`, `lt-summary-muster-2.jpg` bis `-6.jpg`, `science-healthspan-kurve.svg`. Ebenfalls gegen Live-Settings (Bild-Picker) prüfen.

## 4. Archivieren oder verschieben

| Was | Vorschlag |
|---|---|
| `.playwright-mcp/` (21 Konsolen-Logs/Snapshots vom 02.04.2026, 732 KB) | löschen und in `.gitignore` aufnehmen |
| 5 `superseded`-Docs im `docs/`-Root | `docs/archive/` |
| Juli-Snapshots (`briefing-*`, `geo-*-2026-07-29`, `documentation-system-audit-2026-07-10.md`, `mobile-lp-audit-2026-06-04.md`, `ueber-lifetime-rebuild-prompt.md`) | `docs/archive/2026-07_briefings-analysen/` |
| Entwurfs-HTML und Ordner Okt./Nov. im `docs/`-Root (über 30 `entwurf-*`-Dateien/-Ordner, z. B. 12 Supplement-PDP-Entwürfe vom 05.–16.11.) | `docs/entwuerfe/` oder nach Umsetzung ins Archiv |
| Lose Bilder im `docs/`-Root (`cover-*.png` ×8, `entwurf-*-hero*.jpg/.webp`, `entwurf-ag1-instrument-serif.woff2`) | in den zugehörigen Entwurfs- oder Blog-Ordner |
| Python-Generatoren und Dashboard-Daten im `docs/`-Root (`blog-cover-generator.py`, `blog-svg-generator.py`, `push-dashboard*.py/.json`) | `scripts/` oder `docs/tools/` |
| Große Binärdateien in `docs/pilotpraxis/` (`*.mp4`, `test-video.mp4`, PDF), `docs/` gesamt 41 MB | `test-video.mp4` löschen, Videos außerhalb des Repos ablegen |
| `.cursor/` (nur noch `commands.json`, `mcp.json`) und `.agents/skills/` (`frontend-design` doppelt zu `.claude/skills/frontend-design`, `ux-design` aus fremdem Repo) | prüfen, ob Cursor/Codex noch genutzt wird, sonst archivieren |
| `.impeccable/critique/` (2 Berichte Okt.) | ok als Arbeitsstand, ggf. nach `docs/archive/` |

## Kurz

Der Kern ist sauber geregelt (CLAUDE.md als einziges Regelwerk, AGENTS.md verweist nur). Handlungsbedarf: die zwei Status-Docs hinken zwei Wochen hinterher (Bundle-Seite, 3 neue NMN-Artikel), `lt-check` erzeugt 372 Fehlalarme, `lt-age-test-guide` verletzt die Heading-Regel, und rund 85 eigene Sections, 3 Snippets, 1 Block und 9 Assets sind im Repo unbenutzt.
