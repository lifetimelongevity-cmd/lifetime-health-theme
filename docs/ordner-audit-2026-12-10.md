---
status: snapshot
stand: 2026-12-10
---

# Ordner-Audit Theme, 10.12.2026

Automatischer Lauf (geplante Aufgabe). Geändert wurde nichts außer dieser Datei. Alle Funde sind Vorschläge für BJ.

Grundlage: Repo-Stand `27e3b4a` (theme: push 2026-12-04). Waisen-Prüfung über `templates/*.json`, Section-Gruppen, `{% section %}`, `render`/`include` und Strings in JS/Liquid. Was nur der Theme Manager live hat und nicht im Repo steht, sieht dieser Lauf nicht.

## 1. Markdown-Aufräumbedarf

**Veraltet (Pflicht-Docs aus `CLAUDE.md`)**

- `docs/theme-status.md` ist laut `CLAUDE.md` die Quelle für „Was ist live, was wartet auf Push?“. TL;DR steht auf 17.08., `last_review` auf 19.08., letzter Log-Eintrag 05.11. Bundle-Seite (01.12.) und Push vom 04.12. fehlen. Höchste Priorität.
- `docs/section-heading-stack.md`: `last_review: 2026-05-08`, ältester Pflicht-Doc-Stand.

**Kaputte Verweise auf Dateien, die es im Repo nicht gibt**

| Fehlende Datei | Verwiesen aus |
|---|---|
| `docs/age-dna-product-fact-sheet.md` | `README.md`, `PDP-DNA-UPGRADE/README.md` + `01-rmbc-kontext.md`, `theme-status.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `briefing-science-umbau.md`, `startseite-v2/README.md`, `agedna-pdp-impeccable-2/05-ablauf.md`, 2 Dateien in `age-dna-geo/` |
| `docs/geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-evidence-request-pack-2026-07-29.md`, `geo-prompt-checkpoint-2026-08-14.md` | `docs/README.md` (Tabelle „Active Supporting Docs“), `geo-action-plan.md`, `geo-wettbewerbsanalyse-2026-08-03.md`, `theme-status.md`, `age-dna-geo/*` |
| `docs/limmroth-faktenblatt.md` | `live-pages-map.md`, `briefing-expertenseite-aerzte.md`, `briefing-system1-science-aerzte.md`, `startseite-v2/README.md` |
| `docs/svg-src/…`, `docs/hallmarks-of-aging-body.html`, `docs/longevity-guide-illustrations.py`, `docs/cover-hallmarks-of-aging.png` | `live-pages-map.md` (Z. 214, 248, 346) |
| `docs/design-governance.md`, `docs/design-components.md` (liegen im Archiv) | `theme-status.md`, `homepage-blueprint-v2.md`, `briefing-science-hub.md` |
| `templates/product.13_nmn.json`, `product.13_3_nmn.json`, `product.14_1_test.json`, `homepage.json` | `nmn-angebotsarchitektur.md`, `nmn-blog-geo/nmn-blog-playbook.md`, `homepage-blueprint-v2.md`, `homepage-copy-v2.md` (heute `product.nmn-pulver.json`, `product.age-dna-test.json`, `index.json`) |
| `templates/product.legacy-13-2-nmn.json` | `theme-status.md` |
| Absolute Pfade `/Users/benediktjunker/…` | `science-blueprint-v1.1.md` (4 Links) |
| `_examples/PlumberPowerUpSwiftUI.swift`, `plumber-power-up-preview.html` | `nmn-pdp-umsetzung-status.md` (fremder Inhalt) |

Vermutung: Fact-Sheet, GEO-Ledger und Limmroth-Faktenblatt liegen nur lokal oder im Workspace-Ordner über dem Theme. Entweder einchecken oder die Verweise auf den echten Ort ändern.

**Doppelungen (gleiches Thema, mehrere Arbeitsstände im Hauptordner)**

- AGE&DNA-PDP: `PDP-DNA-UPGRADE/`, `agedna-pdp-v2/`, `agedna-pdp-impeccable/`, `agedna-pdp-impeccable-2/`, `agedna-pdp-impeccable-2026-10-27.md`, `agedna-pdp-distill-2026-08-19.md`, `agedna-pdp-verkaufsseite-2026-10-27.md`, plus drei `entwurf-agedna-*.html`. Sieben Arbeitsstände, keiner als abgelöst markiert.
- Startseite: `homepage-blueprint-v2.md`, `homepage-copy-v2.md`, `homepage-dossier-preview.html`, `startseite-v2/`, vier `entwurf-2026-10-23-*`, drei `entwurf-startseite-*.html`, `ag1-hero-analyse-2026-10-26.md`.
- Science: `briefing-science-hub.md`, `briefing-science-umbau.md`, `briefing-system1-science-aerzte.md`, `science-blueprint-v1.1.md`, `science-copy-v1.1.md`, `wissenschaftsseite-strategie.md`, `copy-unsere-forschung_2026-11-04.md`.
- `docs/documentation-system-audit-2026-07-10.md`: 10 tote Verweise, durch die Regelzusammenführung vom 28.10. überholt.

## 2. Dokumentationslücken

- `docs/README.md` listet fünf GEO-Dateien als „aktiv“, die nicht existieren (s. oben). Der Teil „Active Supporting Docs“ ist englisch, der Rest deutsch.
- `CLAUDE.md` sagt, der Hook prüft `lt-check.mjs` **plus** `shopify theme check`. `.claude/settings.json` ruft nur `node scripts/lt-check.mjs` ohne `--theme-check` auf. Entweder Flag ergänzen oder den Satz in `CLAUDE.md` anpassen.
- `scripts/check-heading-system.js` schlägt aktuell fehl: `sections/lt-age-test-guide.liquid` nutzt die alte Klasse `section-heading` statt `crs-heading-stack` und läuft auf `templates/page.biologisches-alter-testen.json`. Das Skript ist nirgends dokumentiert und nicht im Hook.
- `scripts/fetch-image.js` (Unsplash, braucht `.env`) ist nirgends dokumentiert.
- Konsistent geprüft und in Ordnung: Farb- und Abstandsvariablen aus `CLAUDE.md` existieren alle in `assets/theme.css :root`, DESIGN.md-Werte passen dazu.

## 3. Code-Organisation

**Sections ohne Verwendung: 72 von 253.** Kein Template, keine Gruppe, kein JS referenziert sie. Gruppen:

- 20 x `ss-*` (Section-Store-Importe, z. B. `ss-hero-pro`, `ss-hero-pro-b6628d`, `ss-flexible-tabs-68bfcf`, Hash-Duplikate)
- 10 x `nmn-pdp-v2-*` plus `nmn-pdp-quality-trust` (alte NMN-PDP, abgelöst durch `product.nmn-pulver.json`)
- `lt-hp-*` (consultation, footer, loop, supplements), `lt-lp-*` (authority-block, scarcity-risk, science-evidence, value-stack), `lt-pdp-*` (a2, a3, report-preview, shelf, testimonials, trust-mechanism), `lt-page-*` (ai-coach, dna-basics, dna-details), `lt-campaign-hero/-stack`, `lt-science-hallmarks`, `lt-wiss-messung`, `lt-nad-age-graph`
- `crs-guarantee-block`, `crs-knowledge-base`, `crs-social-quotes`, `crs-timeline`
- Theme-Reste: `bekannt-aus`, `collection-description`, `cta-card-grid`, `hero-lifetime-section`, `image-with-hotspots`, `lifetime-bento`, `lifetime-collection-nav`, `lifetime-trustbar`, `longevity-start`, `main-blog`, `main-article-comments`, `main-article-navigation`, `result-preview`, `scrolling-images`, `slideshow-animated`

Vollständige Liste: per Skript reproduzierbar (Section-Name nirgends außerhalb der eigenen Datei gefunden). Vor dem Verschieben nach `_archive/` per Shopify-MCP gegenprüfen, dass kein live zugewiesenes Template sie nutzt.

**Snippets ohne `render`:** `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-subtitle` (gehören zur alten NMN-PDP).

**Assets ohne Referenz (12):** `component-collection-tabs.js`, `component-recently-viewed.js`, `lifetime-collection-grid.css`, `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `lt-summary-muster-2…6.jpg`, `app-snps-detail.png`, `science-healthspan-kurve.svg`.

**Template prüfen:** `templates/product.spicegems-swatch.liquid` (App-Rest? Am Produkt per `templateSuffix` gegenprüfen).

**Abhängigkeiten:** `package.json` führt `lucide-react`. Kein Code nutzt es (Theme ist Vanilla JS, Icon-Regel ist Phosphor). Entfernen. `dotenv` wird nur von `fetch-image.js` gebraucht.

**Skills doppelt:** `frontend-design` liegt in `.agents/skills/` und `.claude/skills/`. `skills-lock.json` verweist für `ux-design` auf `civitai/civitai`, das passt nicht zum Projekt.

**Code im Doku-Ordner:** 19 Skripte (`.py`, `.js`) in `docs/`, z. B. `blog-svg-generator.py`, `blog-cover-generator.py`, `push-dashboard.py`, `age-dna-geo/tools/*.py`. Wiederverwendbare Werkzeuge gehören nach `scripts/`, Einmal-Skripte zum jeweiligen Entwurf ins Archiv.

## 4. Archivieren oder verschieben

- **Repo-Gewicht:** `docs/` hat 41 MB und 178 Bilder, Videos und Fonts, u. a. `pilotpraxis/img/pilotpraxis-vsl-kardio.mp4` (4,3 MB), `pilotpraxis/test-video.mp4`, `pilotpraxis-muster-kardiologie.pdf` (1,7 MB). Videos und PDFs aus Git nehmen (Drive oder Shopify Files).
- **Lose Dateien im `docs/`-Wurzelordner:** 8 x `cover-*.png`, 3 x `entwurf-ag1-hero-*.jpg`, `entwurf-ag1-instrument-serif.woff2`, `entwurf-startseite-hero*.webp`. In Unterordner zum jeweiligen Entwurf oder Blog-Cluster.
- **Nach `docs/archive/`:** die PDP-Entwürfe vom 05.–16.11. (12 x `entwurf-*-pdp-*.html` samt Ordnern), sobald die Supplement-PDPs umgesetzt sind; `entwurf-2026-10-23-*`; `entwurf-startseite-*`; `documentation-system-audit-2026-07-10.md`; abgelöste AGE&DNA-PDP-Stände (alles bis auf den, auf den `pdp-system.md` verweist).
- **Nach `_archive/`:** die 72 ungenutzten Sections, 3 Snippets und 12 Assets aus Abschnitt 3, nach MCP-Gegenprüfung. Vorbild: `_archive/2026-07-23_nmn-template-cleanup/`.
- **`.cursor/`** (`commands.json`, `mcp.json`) ist nach der Regelzusammenführung übrig. Prüfen, ob Cursor noch genutzt wird.

## Vorgeschlagene Reihenfolge

1. `theme-status.md` auf den Stand 04.12. bringen.
2. Fact-Sheet, GEO-Ledger und Limmroth-Faktenblatt einchecken oder Verweise korrigieren; `docs/README.md` bereinigen.
3. Hook-Beschreibung in `CLAUDE.md` und `settings.json` angleichen; `lt-age-test-guide` auf `crs-heading-stack` umstellen.
4. Ungenutzte Sections, Snippets und Assets nach MCP-Gegenprüfung archivieren; `lucide-react` entfernen.
5. Entwürfe und Medien aus `docs/` archivieren bzw. auslagern.
