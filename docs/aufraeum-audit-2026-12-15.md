---
status: snapshot
last_review: 2026-12-15
canonical_for: aufraeum-audit-theme-ordner
---

# Aufräum-Audit Theme-Ordner (15.12.2026)

Automatischer Lauf der Routine „Shopify-code-cleaner“. **Nur Befund, nichts wurde gelöscht, verschoben oder am Theme geändert.** Geprüft gegen den Repo-Stand `27e3b4a` (Theme-Manager-Push 04.12.2026) und gegen die Template-Zuweisungen im Shopify-Admin (Produkte, Seiten, Kollektionen, Artikel, abgefragt am 15.12.).

Grenzen der Prüfung: „Ungenutzt“ heißt hier „in keinem Template, keiner Section-Group, keinem Layout und keinem `render` im Repo referenziert“. Nicht geprüft ist, ob der Theme-Editor im Live-Theme einen Stand hat, der noch nicht im Repo liegt. Die Git-Historie im Container reicht nur bis 19.11.2026, deshalb ist nicht belegbar, ob fehlende Docs gelöscht wurden oder nie im Repo lagen.

## Kurzfassung

| Bereich | Befund |
|---|---|
| Markdown | 159 Dateien. 213 Verweise auf Dateien, die es im Repo nicht gibt, in 61 Docs. `docs/README.md` und `docs/theme-status.md` sind die zwei, die wirklich stören. |
| Doku gegen Code | `theme-status.md` steht im Kopf auf August, drei der neun To-Dos sind erledigt oder gegenstandslos. Bundle-Seite, Pilotpraxis und die Verwaist-Liste der Page-Templates fehlen oder sind überholt. |
| Code | 105 von 249 Sections hängen in keinem Template. 30 weitere hängen nur an Templates ohne zugewiesene Seite. 4 Snippets, 12 Assets, 1 Block und 3 Layouts ohne Verweis. `package.json` führt eine Abhängigkeit ohne Nutzer. |
| Archiv-Kandidaten | 21 Playwright-Logs vom April, rund 5,5 MB doppelte Pilotpraxis-Dateien, 26 abgeschlossene PDP-Entwürfe in `docs/`, 5 Docs mit `status: superseded`. |

## 1 Markdown: Aufräumbedarf

**Kaputte Verweise in aktiven Leit-Docs (beheben):**

- `docs/README.md` Zeile 32 nennt fünf GEO-Docs als „aktiv“, die es nicht gibt: `geo-prompt-panel.md`, `geo-prompt-baseline-2026-07-29.md`, `geo-claim-ledger.md`, `age-dna-product-fact-sheet.md`, `age-dna-evidence-request-pack-2026-07-29.md`. Das Fact-Sheet wird in 11 weiteren Docs als Beleg-Quelle zitiert (u. a. `theme-status.md`, `PDP-DNA-UPGRADE/README.md`, `homepage-copy-v2.md`). Entweder liegen die Dateien im Workspace außerhalb des Themes, dann den Pfad dort nennen, oder sie fehlen wirklich.
- `docs/theme-status.md` verweist auf `docs/geo-prompt-checkpoint-2026-08-14.md` (fehlt), `docs/design-governance.md` und `docs/design-components.md` (seit 28.10. im Archiv), `templates/product.legacy-13-2-nmn.json` (fehlt) und `sections/lt-collection-register.liquid` (fehlt, auch in `collection-all-spec.md`).
- `docs/live-pages-map.md` verweist auf `page.agedna-ergebnis-dna-1.json` (fehlt, die unpublizierte Seite `agedna-details-genetik` zeigt noch darauf), auf `docs/svg-src/` (liegt unter `docs/age-dna-geo/svg-src/`), `docs/hallmarks-of-aging-body.html`, `docs/cover-hallmarks-of-aging.png`, `docs/longevity-guide-illustrations.py` und `_archive/2026-05-08_workspace-cleanup/` (alle nicht im Repo).
- `.claude/skills/lt-section/SKILL.md` nennt als Theme-Root einen festen Mac-Pfad. In Cloud-Sitzungen stimmt er nicht. Besser „das Repo-Root“.
- `docs/startseite-v2/README.md` beschreibt `startseite.html`, `baue-index.py`, `vergleich.mjs`, `upload-bilder.py` und `upload-ziele.json`. Im Ordner liegen nur `bilder/` und `upload-ergebnis.json`.

**Veraltet:**

- `docs/theme-status.md`: Frontmatter `last_review: 2026-08-19`, TL;DR „Stand 17.08.“, letzter Log-Eintrag 05.11. Seitdem fehlen Pilotpraxis-Seiten (18. bis 27.11.), Bundle-Seite mit Staffel und Menüpunkt (01.12.) und der Push vom 04.12.
- `docs/archive/README.md`: `last_review: 2026-07-10`, die Strukturtabelle kennt die beiden datierten Archiv-Ordner vom 28.10. und 17.11. nicht.
- `docs/geo-strategy.md` (08.07.), `docs/geo-action-plan.md` (03.08.), `docs/blog-design-best-practices.md` (06.07.), `docs/lifetime-doctor-quiz-spec.md` (19.05.) tragen `status: living`, wurden aber seit Monaten nicht geprüft. Entweder prüfen oder auf `snapshot` setzen.
- `docs/documentation-system-audit-2026-07-10.md` beschreibt die Regelstruktur vor der Zusammenführung vom 28.10. (12 tote Verweise). Gehört ins Archiv.

**Dubletten:** Keine inhaltsgleichen Markdown-Dateien. Thematisch überlappen `agedna-pdp-impeccable/`, `agedna-pdp-impeccable-2/`, `agedna-pdp-impeccable-2026-10-27.md`, `agedna-pdp-v2/` und `agedna-pdp-verkaufsseite-2026-10-27.md` (fünf Arbeitsstände zur selben PDP).

**Unkritisch:** Rund 60 der 213 toten Verweise zeigen bewusst auf Nachbar-Repos (`lifetime-ads/`, `lifetime-schreibstil/`, `lifetime-mockups/`, `lifetime-epigenetik/`) oder auf Shopify-Files. Weitere 30 liegen in `docs/archive/` und dürfen dort veralten.

## 2 Doku-Lücken und Abweichungen zum Code

1. **`theme-status.md` To-Dos:** Nr. 5 (`lt-pdp-hero` auf Heading-Snippet) ist im Code erledigt, die Section nutzt `crs-heading-stack`. Nr. 8 (NMN-Kapseln noch ACTIVE) ist erledigt, das Produkt steht auf DRAFT. Nr. 9 nennt ein Template, das es nicht mehr gibt.
2. **`live-pages-map.md` fehlt:** `/pages/bundle` (`page.bundle.json`, publiziert, seit 01.12. im Menü) und `/pages/pilotpraxis-kardiologie` (`page.pilotpraxis-kardiologie.liquid`, publiziert, eigenes Layout `pilotpraxis`). Für `page.pilotpraxis-orthopaedie.liquid` gibt es im Admin keine Seite.
3. **Verwaist-Liste in `live-pages-map.md` (Abschnitt „Verwaiste Page-Templates“) ist überholt.** `lifetime-app` und `nmn-details` hängen inzwischen an publizierten Seiten. Dafür fehlen in der Liste `dna-lp`, `dna-lp-pdp`, `dna-details`, `science-hub`, `faq`, `legal`. Aktueller Stand unten in Abschnitt 3.
4. **Produkte zeigen auf Templates, die es nicht gibt:** `brain-cell-bundle` (UNLISTED, also per Link erreichbar) und `herz-kreislauf-bundle` (DRAFT) auf `bundles`, `lifetime-nmn-kapseln` (DRAFT) auf `nmn`, `professionelle-schlafanalyse` (DRAFT) auf `schlafanalyse`. Shopify fällt dann auf `product.json` zurück. Bei `brain-cell-bundle` lohnt ein Blick, ob das so gewollt ist.
5. **`scripts/check-heading-system.js` ist nirgends dokumentiert und schlägt fehl:** `sections/lt-age-test-guide.liquid` nutzt noch die alte `section-heading`-Klasse. Der Hook und der Skill rufen nur `lt-check.mjs` auf. Entweder die Prüfung in `lt-check.mjs` übernehmen oder das Skript streichen.
6. **`pdp-system.md`** nennt sechs Bundle-Templates auf der alten Kette, sagt aber nicht, dass drei davon (`02_01`, `02_03`, `bundle_01_fokus`) nur an DRAFT-Produkten hängen.
7. **`_examples/README.md`** zeigt Muster mit CSS in `assets/section-*.css`. `CLAUDE.md` verlangt CSS in der Section. Einen Satz zur Einordnung ergänzen oder die Muster umstellen.

## 3 Code-Organisation

**Sections ohne jeden Verweis (105).** Keine davon steht in einem Template, einer Section-Group oder einem Layout:

- Combine-Erbe und Section-Store (44): `before-after`, `bekannt-aus`, `cart-recommendations`, `collection-description`, `countdown`, `cta-card-grid`, `featured-collection-tabs-3`, `flex-cards`, `flex-slideshow`, `helper-product-variant`, `image-with-hotspots`, `main-article`, `main-article-comments`, `main-article-navigation`, `main-blog`, `main-list-collections`, `product-quick-view`, `result-preview`, `scrolling-images`, `search`, `shop-the-look`, `slideshow-animated`, `testimonials`, `text-columns` und 20 `ss-*`. Achtung: `cart-recommendations`, `product-quick-view` und `helper-product-variant` lädt das Theme-JS zur Laufzeit über die Section Rendering API. Die drei bleiben.
- Ältere LIFETIME-Sections (61): 11 `nmn-pdp-v2-*` plus `nmn-pdp-quality-trust` (NMN-PDP ist seit 22.10. auf der neuen Kette), 14 `lt-pdp-*` (`a2-aufklaerungs-bruecke`, `a3-process-press`, `app-switch`, `compare`, `final-cta`, `ideal-candidate`, `laborwerte`, `mechanism`, `process`, `report-preview`, `shelf`, `testimonials`, `trust-mechanism`), 7 `lt-hp-*` (`consultation`, `footer`, `journey`, `loop`, `problem`, `problem-v2`, `social-proof`, `supplements`), 4 `lt-lp-*`, 6 `crs-*` (`expert-quotes`, `feature-grid`, `guarantee-block`, `knowledge-base`, `social-quotes`, `timeline`), dazu `hero-lifetime-section`, `hero-lifetime-test`, `lifetime-bento`, `lifetime-collection-nav`, `lifetime-trustbar`, `longevity-start`, `lt-about-mission`, `lt-campaign-hero`, `lt-campaign-stack`, `lt-comparison-table`, `lt-expert-scope`, `lt-nad-age-graph`, `lt-page-ai-coach`, `lt-page-dna-basics`, `lt-page-dna-details`, `lt-quote`, `lt-science-hallmarks`, `lt-stat-callout`, `lt-wiss-messung`.

`theme-status.md` To-Do 6 will `lt-hp-problem-v2` noch auf das Heading-Snippet umstellen. Die Section hängt in keinem Template mehr, das To-Do kann weg.

**Sections, die nur an Templates ohne zugewiesene Seite hängen (30):** u. a. die sechs `lt-dna-lp-*`, `lt-legal-header`, `lt-science-messebenen`, `crs-customer-reviews`, `crs-metrics-row`, `products-bundle`, `products-set`, `main-collection-product-grid`, `main-collection-banner`. Die letzten beiden fallen mit den fünf ungenutzten Collection-Templates.

**Templates ohne Zuweisung im Admin:**

- Seiten ohne Shopify-Page: `contact`, `kontakt`, `faq`, `legal`, `dna-details`, `dna-lp`, `dna-lp-pdp`, `kit-builder`, `bundle-builder`, `meine-routine` (Slug leitet seit Juli per 301 um), `schlafanalyse`, `science-hub`, `testimonials`, `pilotpraxis-orthopaedie`, `legacy-agedna-landing-termin`.
- Nur an unpublizierten Seiten: `nmn`, `blog`, `produkte`, `buecher-und-dokus`, `agedna-ergebnis-age`, `agedna-details`.
- Kollektionen: nur `katalog` ist zugewiesen (an `/collections/all`). Ohne Zuweisung: `alle-produkte`, `kollektion_2026`, `labortests`, `longevity-sets`, `supplements`.
- `page.quiz-age-lp.json` bleibt, es läuft über `?view=quiz-age-lp` als Ads-Ziel.
- Alle 34 Artikel-Templates sind zugewiesen, alle 12 Supplement-PDPs ebenso.

Wie in `live-pages-map.md` vermerkt: Jedes dieser Page-Templates rendert weiter per `?view=`. Wer alte Claims loswerden will, muss die Datei entfernen.

**Snippets ohne `render` (4):** `nmn-pdp-benefit-surface`, `nmn-pdp-quality-pills`, `nmn-pdp-rating-hero`, `nmn-pdp-subtitle`. Gehören zur abgelösten NMN-Kette.

**Assets ohne Verweis (12, 833 KB):** `app-snps-detail.png`, `component-collection-tabs.js`, `component-recently-viewed.js`, `lifetime-collection-grid.css`, `lt-science-hero.jpg`, `lt-science-limmroth.jpg`, `lt-summary-muster-2.jpg` bis `-6.jpg`, `science-healthspan-kurve.svg`. Drei `science-*.svg` in `assets/` sind byte-gleich mit ihren `science-svg-*`-Snippets, gebraucht wird nur das Snippet.

**Sonstiges:**

- `blocks/ai_gen_block_2f90baf.liquid` wird nirgends eingesetzt.
- `layout/popup.liquid`, `layout/theme.campaign.liquid`, `layout/theme.pdp-landing.liquid`: kein Template setzt sie. `theme.pdp-landing` hatte als letzten Nutzer ein Template, das seit 19.05. in `_archive/` liegt.
- `package.json`: `lucide-react` hat keinen Nutzer und widerspricht der Icon-Regel (Phosphor thin, kein Framework). `dotenv` braucht nur `scripts/fetch-image.js` (Unsplash-Abruf), das selbst nur noch in archivierten Regeln vorkommt. Beide Abhängigkeiten und das Skript können raus.
- `skills-lock.json` führt `ux-design`, der Skill liegt nur in `.agents/skills/`. `frontend-design` liegt identisch in `.agents/skills/` und `.claude/skills/`.

## 4 Archivieren oder verschieben

| Was | Wohin | Warum |
|---|---|---|
| `.playwright-mcp/` (21 Dateien, 732 KB) | löschen, in `.gitignore` aufnehmen | Konsolen-Logs und Seiten-Snapshots einer Sitzung vom 02.04.2026 |
| `docs/pilotpraxis/img/` (24 Dateien, rund 5,5 MB) | Dubletten entfernen, Vorschau auf `assets/` zeigen lassen | Byte-gleich mit `assets/pilotpraxis-*`, darunter ein 4,3-MB-Video. Dazu `docs/pilotpraxis/test-video.mp4` (876 KB) |
| `docs/entwurf-ag1-instrument-serif.woff2`, `docs/pilotpraxis/lt-instrument-serif.woff2` | entfernen | Dritte und zweite Kopie von `assets/lt-instrument-serif.woff2` |
| 13 Ordner und 20 HTML-Dateien `docs/entwurf-*-pdp-*` (rund 17 MB) | `docs/archive/2026-11_pdp-entwuerfe/` | Alle 12 Supplement-PDPs und NAD⁺ sind umgesetzt und live |
| `docs/entwurf-startseite-*`, `docs/entwurf-ag1-hero-*.jpg`, `docs/entwurf-2026-10-23-*`, `docs/ag1-hero-analyse-2026-10-26.md` | `docs/archive/2026-10_startseite-entwuerfe/` | Entwurfsrunde Oktober, abgeschlossen |
| `docs/homepage-blueprint-v2.md`, `docs/homepage-copy-v2.md`, `docs/science-blueprint-v1.1.md`, `docs/science-copy-v1.1.md`, `docs/lifetime-quiz-spec.md` | `docs/archive/drafts/` | Tragen selbst `status: superseded` |
| `docs/documentation-system-audit-2026-07-10.md`, `docs/ueber-lifetime-rebuild-prompt.md`, `docs/pdp-startprompt.md` (falls nicht mehr genutzt) | `docs/archive/prompts/` bzw. `legacy-root-files/` | Einmal-Prompts und ein überholter Audit |
| 8 `docs/cover-*.png` | `docs/blog-svg/` oder eigener Ordner `docs/blog-cover/` | Blog-Cover liegen lose im Wurzelordner von `docs/` |
| `docs/blog-cover-generator.py`, `docs/blog-svg-generator.py`, `docs/push-dashboard*.py`, `docs/push-dashboard-*.json` | `scripts/` | Werkzeuge, keine Doku |
| 12 `nmn-pdp-v2-*`-Sections und 4 `nmn-pdp-*`-Snippets | `_archive/2026-12_nmn-v2-kette/` | Abgelöst seit 22.10., nirgends referenziert |
| Übrige 90 Sections ohne Verweis, 21 Templates ohne Zuweisung | `_archive/`, nach Freigabe durch BJ | Vorher gegen den Live-Stand im Theme-Editor prüfen |
| `.impeccable/critique/` (2 Dateien vom Oktober) | belassen | Wird von `docs/agedna-pdp-impeccable-2/03-zusage.md` zitiert |

`docs/` hat 95 lose Dateien im Wurzelordner und 41 MB. Nach den Verschiebungen oben bleiben dort rund 40 Dateien.

## Reihenfolge, falls umgesetzt wird

1. `docs/README.md`, `docs/theme-status.md` und die Verwaist-Liste in `live-pages-map.md` richtigstellen (reine Doku, kein Risiko).
2. `.playwright-mcp/`, Dubletten in `docs/pilotpraxis/`, `lucide-react`, `fetch-image.js` entfernen (kein Theme-Bezug).
3. Entwürfe und superseded Docs ins Archiv.
4. Sections, Snippets, Assets und Templates erst nach Freigabe, weil das den Live-Stand berührt und über den Theme Manager läuft.
