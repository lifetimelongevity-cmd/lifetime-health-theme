---
status: snapshot
date: 2026-12-20
source: Routine „Shopify-code-cleaner“ (automatisch, nur Befund, nichts verschoben oder gelöscht)
---

# Aufräum-Audit Theme-Ordner, 20.12.2026

Stand: `main` bis 27e3b4a (Push 04.12.2026). Geprüft: 159 Markdown-Dateien, 253 Sections, 91 Snippets, 172 Assets, 118 Templates.
Methode: Link-Check über alle aktiven `.md` (ohne `docs/archive/` und Impeccable-Skill), Section-Nutzung per JSON-Parse aller Templates und Section-Gruppen, Snippet- und Asset-Referenzen per Volltextsuche in Liquid, JS, CSS und JSON.

## 1. Markdown cleanup needed

**Verweise auf Dateien, die es im Repo nicht gibt** (nie committet oder lokal auf BJs Mac):

| Fehlende Datei | Verwiesen aus |
|---|---|
| `docs/age-dna-product-fact-sheet.md` | `theme-status.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `briefing-science-umbau.md`, `startseite-v2/README.md`, `PDP-DNA-UPGRADE/README.md` + `01-rmbc-kontext.md`, `agedna-pdp-impeccable-2/05-ablauf.md`, `age-dna-geo/` (2×), **und `docs/README.md`** |
| `docs/limmroth-faktenblatt.md` | `live-pages-map.md`, `startseite-v2/README.md`, `briefing-expertenseite-aerzte.md`, `briefing-system1-science-aerzte.md` |
| `docs/geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `geo-prompt-checkpoint-2026-08-14.md`, `age-dna-evidence-request-pack-2026-07-29.md` | `docs/README.md`, `geo-action-plan.md`, `theme-status.md`, `age-dna-geo/` |
| `docs/hallmarks-of-aging-body.html`, `longevity-guide-illustrations.py`, `svg-src/hallmarks-zwoelf-gruppen.svg`, `cover-hallmarks-of-aging.png` | `live-pages-map.md` |
| `sections/lt-collection-register.liquid` | `theme-status.md`, `collection-all-spec.md` |
| `templates/product.legacy-13-2-nmn.json` | `theme-status.md` |
| `templates/product.13_nmn.json` (liegt in `_archive/2026-07-23_nmn-template-cleanup/`) | `nmn-angebotsarchitektur.md`, `nmn-blog-geo/nmn-blog-playbook.md` |
| `docs/design-governance.md`, `design-components.md` (liegen in `docs/archive/2026-10-28_regeln-zusammengefuehrt/`) | `theme-status.md`, `homepage-blueprint-v2.md`, `briefing-science-hub.md` |
| `_archive/2026-05-08_workspace-cleanup/` | `live-pages-map.md` |
| Absolute Mac-Pfade `/Users/benediktjunker/…` (4×) | `science-blueprint-v1.1.md` |
| `_examples/PlumberPowerUpSwiftUI.swift` (fremdes Projekt) | `nmn-pdp-umsetzung-status.md` |

Entscheidung nötig: Fehlende Faktenblätter (AGE&DNA, Limmroth, GEO-Panel) ins Repo holen oder die Verweise entfernen. Archiv-Ziele auf den Archivpfad umbiegen.

**Veraltete Living-Docs:**
- `docs/theme-status.md`: `last_review` 19.08.2026, TL;DR vom 17.08. CLAUDE.md nennt die Datei als Quelle für „Was ist live, was wartet auf Push?“. Die Bundle-Seite (Commit 57ba595, 01.12., „nicht gepusht“) und der Push vom 04.12. fehlen.
- `docs/section-heading-stack.md`: `last_review` 08.05.2026.
- `docs/nmn-pdp-umsetzung-status.md`: `living`, aber `last_review` 24.07.2026 und Inhalt bezieht sich auf das archivierte `product.13_nmn.json`. Kandidat für `docs/archive/`.
- `docs/README.md`: Tabelle „Active Supporting Docs“ listet fünf GEO-Dateien, die es nicht gibt (siehe oben).

**Dubletten / Überschneidungen:** `homepage-blueprint-v2.md` + `homepage-copy-v2.md` + `startseite-v2/README.md` + vier `entwurf-2026-10-23-*.md`; `science-blueprint-v1.1.md` + `science-copy-v1.1.md` + `briefing-science-hub.md` + `briefing-science-umbau.md` + `wissenschaftsseite-strategie.md`; `agedna-pdp-impeccable-2026-10-27.md` + `agedna-pdp-impeccable-2/` + `agedna-pdp-verkaufsseite-2026-10-27.md` + `agedna-pdp-distill-2026-08-19.md`. Jeweils Arbeitsstände zu Seiten, die inzwischen live sind.

## 2. Documentation gaps

- **`/pages/bundle`** (`page.bundle.json`, `lt-bundle-bau.liquid`) fehlt in `live-pages-map.md` und `theme-status.md`. `docs/bundle-seite/` hat kein README.
- `live-pages-map.md`: letzte datierte Notiz 30.07.2026 trotz `last_review` 17.11.
- `docs/documentation-system-audit-2026-07-10.md` ist durch die Regel-Zusammenführung vom 28.10. überholt (acht tote Verweise). Ins Archiv.

## 3. Code organization issues

**46 `lt-`/`crs-`-Sections in keinem Template oder keiner Section-Gruppe** (nur per Preset im Editor einfügbar). Vor dem Archivieren mit `templateSuffix` und Theme-Editor am Live-Theme gegenprüfen:
`crs-expert-quotes crs-feature-grid crs-guarantee-block crs-knowledge-base crs-social-quotes crs-timeline lt-about-mission lt-campaign-hero lt-campaign-stack lt-comparison-table lt-expert-scope lt-hp-consultation lt-hp-footer lt-hp-journey lt-hp-loop lt-hp-problem lt-hp-problem-v2 lt-hp-social-proof lt-hp-supplements lt-lp-authority-block lt-lp-scarcity-risk lt-lp-science-evidence lt-lp-value-stack lt-nad-age-graph lt-page-ai-coach lt-page-dna-basics lt-page-dna-details lt-pdp-a2-aufklaerungs-bruecke lt-pdp-a3-process-press lt-pdp-app-switch lt-pdp-compare lt-pdp-expert lt-pdp-final-cta lt-pdp-ideal-candidate lt-pdp-laborwerte lt-pdp-mechanism lt-pdp-process lt-pdp-report-preview lt-pdp-shelf lt-pdp-testimonials lt-pdp-trust-mechanism lt-quote lt-science-hallmarks lt-science-limmroth lt-stat-callout lt-wiss-messung`

**Sections ohne Preset und ohne Verwendung (sicher tot):** `bekannt-aus`, `hero-lifetime-test`, `longevity-start`, `helper-product-variant`, `main-article`, `main-article-comments`, `main-article-navigation`, `main-blog`, `main-list-collections` (Artikel, Blog und Sammlungsliste laufen über `lt-article`, `lt-blog-index` usw.). `helper-*`, `cart-recommendations`, `product-quick-view` werden per JS geladen und bleiben.

**Assets ohne Referenz:** `component-collection-tabs.js`, `component-recently-viewed.js`, `lifetime-collection-grid.css`, `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `science-healthspan-kurve.svg`, `app-snps-detail.png`.

**Abhängigkeiten:** `package.json` führt `lucide-react` (React-Iconset, im Theme nirgends genutzt, widerspricht der Phosphor-Regel). `dotenv` braucht nur `scripts/fetch-image.js`.

**Werkzeug-Reste:** `.cursor/commands.json` + `.cursor/mcp.json` (Cursor-Regeln seit 28.10. archiviert). `.agents/skills/` (`frontend-design`, `ux-design` aus civitai) plus `skills-lock.json` doppeln `.claude/skills/frontend-design`. `scripts/check-heading-system.js` wird von keinem Hook und keinem Doc aufgerufen.

## 4. Files to archive or move

- **`docs/`-Wurzel (41 MB):** 46 `entwurf-*`-Dateien und -Ordner, 8 `cover-*.png`, drei Hero-WebPs, eine `.woff2`, `push-dashboard*.py/json`, `blog-*-generator.py`. Vorschlag: Entwürfe vor 01.11.2026 nach `docs/archive/entwurf/`, Supplement-PDP-Entwürfe vom 05.–16.11. in einen Ordner `docs/pdp-supplement-entwuerfe-2026-11/`, Cover-Bilder zu den Artikel-Ordnern (`age-dna-geo/`, `cluster2-blog/`), Python-Werkzeuge nach `scripts/` oder `docs/tools/`.
- **`docs/pilotpraxis/` (8,3 MB)** und **`docs/startseite-v2/` (5,1 MB)**: größte Ordner, prüfen ob noch aktiv.
- Nach `docs/archive/`: `documentation-system-audit-2026-07-10.md`, `nmn-pdp-umsetzung-status.md`, `ueber-lifetime-rebuild-prompt.md` (Platzhalter-Pfade `sections/…team-grid…`), `ag1-hero-analyse-2026-10-26.md`, `mobile-lp-audit-2026-06-04.md`.
- Nach `_archive/2026-12-20_orphans/`: die neun toten Sections und sieben Assets aus Abschnitt 3, sobald am Live-Theme bestätigt.
