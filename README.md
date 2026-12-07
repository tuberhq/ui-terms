# UI Terms

A free multilingual reference for familiar words in everyday web and mobile apps, including shops, social apps, booking, office tools and utilities. Look up buttons, labels, statuses and short errors before writing new UI copy. The dataset is intended for app builders and coding assistants.

1,754 entries · 37 languages · 52,221 populated cells · 32,325 strong (61.9%) · 19,896 need review (38.1%).

## Why

AI-written and machine-translated apps often pick stiff, outdated or literal words. This list gives the words people already see every day in their phone and browser, taken from human translations in well-known open-source products. Only the current versions of those products are used.

| English | Vietnamese | Spanish | German | Japanese | French | Portuguese (BR) |
| --- | --- | --- | --- | --- | --- | --- |
| Settings | Cài đặt | Configuración | Einstellungen | 設定 | Paramètres | Configurações |
| File | Tệp | Archivo | Datei | ファイル | Fichier | Arquivo |
| Sign in | Đăng nhập | Iniciar sesión | Anmelden | ログイン | Se connecter | Fazer login |
| Delete | Xóa | Eliminar | Löschen | 削除 | Supprimer | Excluir |
| Try again | Thử lại | Reintentar | Erneut versuchen | 再試行 | Réessayer | Tentar novamente |
| No results | Không có kết quả | Sin resultados | Keine Ergebnisse | 結果がありません | Aucun résultat | Nenhum resultado |

Nothing here is machine-translated. When no source attests a word in a language, the cell is empty.

## Quick start

Use a language file straight from a CDN:

```js
const vi = await fetch("https://cdn.jsdelivr.net/gh/tuberhq/ui-terms@main/data/vi.json").then((r) => r.json());
vi.settings; // "Cài đặt"
```

Tell your coding assistant to use it: copy [AGENTS.md](AGENTS.md) into your project's `AGENTS.md`, `CLAUDE.md` or `.cursorrules`.

Search every language in the browser with [index.html](index.html), also published through GitHub Pages.

## Found a wrong or dated word?

[Open an issue](../../issues/new?template=wrong-term.yml). Include the term ID, the language, the better word, and where people see it, such as an app or OS screen. Pull requests that change `data/` by hand are not accepted, because the files are generated. Reports go into the next build as curated preferences.

## Use it

Copy a language file from `data/` into your project. Each file maps term IDs to strong wording for that locale. Wording that needs review is in `data/review/<locale>.json` and appears in grey with a “needs review” tag on the search page. The full JSON includes `confidence` for each cell. The CSV keeps all wording with a companion `<locale>_confidence` column for each language. For a quick lookup, use the GitHub Pages search, open `terms.csv`, or run `python3 scripts/lookup.py vi settings`. Use `terms.json` to inspect source votes and alternatives before choosing a term for your context.

For country, region and language pickers, use the optional `data/names/<locale>.json`. It contains CLDR maps named `territories` and `languages`, keyed by CLDR codes. The regional Spanish and Portuguese files inherit missing names from their CLDR parent locale. Norwegian Bokmål uses the CLDR Norwegian parent file. Draft names are omitted.

Add the rule in [AGENTS.md](AGENTS.md) to your project's AGENTS.md, CLAUDE.md or .cursorrules so your coding assistant checks the dataset.

## Domain inventory

| Domain | Published | Quota |
| --- | ---: | ---: |
| actions | 220 | 220 |
| navigation | 80 | 80 |
| account | 140 | 140 |
| settings | 64 | 90 |
| notifications | 34 | 50 |
| search | 70 | 70 |
| files | 140 | 140 |
| editing | 90 | 90 |
| sharing | 21 | 40 |
| messaging | 90 | 90 |
| social | 51 | 70 |
| commerce | 75 | 140 |
| payment | 33 | 70 |
| shipping | 38 | 60 |
| calendar | 90 | 90 |
| location | 40 | 40 |
| permissions | 40 | 50 |
| network | 70 | 70 |
| errors | 60 | 60 |
| validation | 80 | 80 |
| accessibility | 11 | 40 |
| office | 67 | 120 |
| developer | 50 | 50 |
| general | 100 | 100 |

Total published: 1,754. Allowlisted OS/browser-only entries: 2.

Requested concepts absent from this snapshot: coupon, wishlist, track order, track shipment.

## Locale coverage

Counts are populated UI cells. Picker names are excluded from the table. Empty cells are omitted from the language JSON files and blank in the CSV. The CSV uses `term_id` for the identifier and `id` for Indonesian. [Coverage and random samples](COVERAGE.md) includes four reproducible samples of 30 rows each.

| Language | Total | Strong | Needs review | actions | navigation | account | settings | notifications | search | files | editing | sharing | messaging | social | commerce | payment | shipping | calendar | location | permissions | network | errors | validation | accessibility | office | developer | general |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inventory | 1754 | — | — | 220 | 80 | 140 | 64 | 34 | 70 | 140 | 90 | 21 | 90 | 51 | 75 | 33 | 38 | 90 | 40 | 40 | 70 | 60 | 80 | 11 | 67 | 50 | 100 |
| en | 1754 | 1710 | 44 | 220 | 80 | 140 | 64 | 34 | 70 | 140 | 90 | 21 | 90 | 51 | 75 | 33 | 38 | 90 | 40 | 40 | 70 | 60 | 80 | 11 | 67 | 50 | 100 |
| zh-CN | 1697 | 1089 | 608 | 215 | 80 | 140 | 62 | 34 | 69 | 137 | 87 | 20 | 89 | 51 | 63 | 23 | 26 | 90 | 37 | 40 | 70 | 60 | 77 | 10 | 67 | 50 | 100 |
| zh-TW | 1567 | 839 | 728 | 205 | 73 | 130 | 58 | 32 | 64 | 127 | 80 | 20 | 84 | 48 | 53 | 19 | 16 | 84 | 31 | 38 | 69 | 56 | 71 | 10 | 51 | 48 | 100 |
| es | 1734 | 1180 | 554 | 219 | 80 | 140 | 64 | 34 | 67 | 139 | 89 | 21 | 89 | 50 | 74 | 33 | 38 | 89 | 40 | 40 | 70 | 58 | 73 | 11 | 66 | 50 | 100 |
| es-419 | 565 | 503 | 62 | 98 | 31 | 42 | 28 | 3 | 18 | 56 | 28 | 8 | 18 | 11 | 0 | 5 | 8 | 28 | 13 | 12 | 26 | 15 | 12 | 6 | 22 | 10 | 67 |
| hi | 886 | 502 | 384 | 133 | 43 | 52 | 31 | 13 | 33 | 83 | 34 | 10 | 41 | 21 | 11 | 8 | 8 | 74 | 20 | 21 | 48 | 26 | 17 | 5 | 36 | 23 | 95 |
| ar | 1464 | 699 | 765 | 174 | 61 | 116 | 57 | 26 | 51 | 121 | 71 | 20 | 78 | 39 | 60 | 32 | 36 | 79 | 37 | 34 | 63 | 48 | 55 | 11 | 54 | 41 | 100 |
| pt-BR | 1698 | 1183 | 515 | 214 | 78 | 140 | 62 | 34 | 68 | 135 | 87 | 20 | 88 | 51 | 68 | 26 | 29 | 89 | 37 | 40 | 70 | 60 | 77 | 10 | 66 | 49 | 100 |
| pt-PT | 1512 | 834 | 678 | 195 | 62 | 119 | 58 | 31 | 59 | 122 | 72 | 19 | 80 | 41 | 63 | 33 | 34 | 79 | 33 | 33 | 61 | 47 | 60 | 9 | 60 | 42 | 100 |
| bn | 691 | 434 | 257 | 106 | 34 | 31 | 28 | 8 | 17 | 62 | 34 | 6 | 27 | 16 | 25 | 10 | 18 | 42 | 16 | 14 | 34 | 15 | 14 | 3 | 26 | 14 | 91 |
| ru | 1689 | 1041 | 648 | 211 | 74 | 136 | 62 | 33 | 64 | 133 | 85 | 20 | 88 | 48 | 71 | 33 | 38 | 88 | 40 | 38 | 69 | 58 | 73 | 11 | 66 | 50 | 100 |
| ja | 1685 | 955 | 730 | 215 | 75 | 137 | 62 | 32 | 67 | 130 | 86 | 20 | 88 | 51 | 70 | 31 | 38 | 86 | 36 | 39 | 69 | 59 | 74 | 11 | 60 | 49 | 100 |
| de | 1738 | 1187 | 551 | 218 | 80 | 140 | 64 | 34 | 68 | 139 | 89 | 21 | 89 | 51 | 73 | 33 | 38 | 88 | 40 | 40 | 70 | 58 | 77 | 11 | 67 | 50 | 100 |
| fr | 1735 | 1151 | 584 | 218 | 80 | 140 | 62 | 34 | 69 | 138 | 88 | 20 | 89 | 51 | 74 | 33 | 38 | 90 | 40 | 40 | 70 | 60 | 74 | 11 | 67 | 49 | 100 |
| ko | 1659 | 1014 | 645 | 215 | 73 | 132 | 61 | 32 | 65 | 131 | 86 | 21 | 86 | 50 | 65 | 30 | 33 | 84 | 36 | 39 | 69 | 59 | 74 | 11 | 58 | 49 | 100 |
| vi | 1461 | 846 | 615 | 182 | 65 | 117 | 54 | 26 | 50 | 117 | 75 | 19 | 81 | 38 | 59 | 31 | 33 | 81 | 37 | 32 | 61 | 45 | 50 | 11 | 57 | 40 | 100 |
| tr | 1630 | 927 | 703 | 207 | 69 | 133 | 62 | 27 | 63 | 131 | 80 | 21 | 87 | 45 | 65 | 33 | 38 | 81 | 40 | 37 | 65 | 54 | 70 | 11 | 62 | 49 | 100 |
| it | 1725 | 1146 | 579 | 218 | 79 | 139 | 63 | 34 | 65 | 137 | 86 | 21 | 89 | 50 | 74 | 33 | 38 | 89 | 40 | 39 | 70 | 59 | 75 | 11 | 66 | 50 | 100 |
| id | 1458 | 818 | 640 | 180 | 62 | 114 | 57 | 23 | 51 | 123 | 70 | 19 | 70 | 37 | 57 | 32 | 37 | 79 | 38 | 33 | 60 | 46 | 59 | 11 | 58 | 42 | 100 |
| ms | 766 | 667 | 99 | 123 | 37 | 52 | 40 | 15 | 25 | 73 | 33 | 13 | 29 | 14 | 7 | 6 | 8 | 48 | 15 | 22 | 40 | 22 | 16 | 7 | 27 | 13 | 81 |
| th | 1285 | 760 | 525 | 166 | 58 | 92 | 51 | 20 | 40 | 107 | 65 | 18 | 52 | 32 | 51 | 29 | 32 | 78 | 33 | 29 | 53 | 41 | 39 | 10 | 55 | 35 | 99 |
| fil | 775 | 647 | 128 | 122 | 37 | 53 | 41 | 15 | 24 | 72 | 34 | 13 | 31 | 15 | 3 | 7 | 8 | 54 | 15 | 23 | 41 | 22 | 16 | 7 | 27 | 14 | 81 |
| pl | 1636 | 1001 | 635 | 205 | 69 | 132 | 62 | 30 | 64 | 133 | 81 | 20 | 87 | 45 | 68 | 33 | 38 | 81 | 40 | 37 | 65 | 54 | 69 | 11 | 63 | 49 | 100 |
| uk | 1663 | 1009 | 654 | 204 | 70 | 134 | 63 | 32 | 64 | 136 | 82 | 20 | 87 | 48 | 66 | 31 | 38 | 85 | 40 | 38 | 70 | 57 | 74 | 11 | 63 | 50 | 100 |
| nl | 1596 | 929 | 667 | 199 | 66 | 128 | 61 | 27 | 59 | 128 | 79 | 20 | 87 | 44 | 65 | 33 | 38 | 83 | 40 | 34 | 65 | 52 | 69 | 11 | 60 | 48 | 100 |
| fa | 1577 | 776 | 801 | 200 | 65 | 123 | 62 | 27 | 60 | 126 | 78 | 18 | 86 | 43 | 64 | 32 | 37 | 84 | 40 | 36 | 64 | 49 | 64 | 11 | 59 | 49 | 100 |
| ur | 777 | 634 | 143 | 124 | 40 | 52 | 41 | 15 | 25 | 73 | 33 | 12 | 28 | 19 | 7 | 6 | 8 | 49 | 15 | 22 | 40 | 23 | 15 | 7 | 28 | 13 | 82 |
| he | 1084 | 440 | 644 | 135 | 44 | 71 | 44 | 18 | 36 | 86 | 53 | 14 | 51 | 27 | 55 | 29 | 33 | 52 | 27 | 26 | 46 | 29 | 39 | 8 | 33 | 29 | 99 |
| sv | 1624 | 940 | 684 | 204 | 71 | 130 | 63 | 27 | 60 | 132 | 79 | 21 | 90 | 44 | 65 | 31 | 33 | 86 | 37 | 37 | 67 | 51 | 76 | 10 | 61 | 49 | 100 |
| cs | 1637 | 1014 | 623 | 209 | 69 | 132 | 62 | 28 | 62 | 132 | 82 | 21 | 87 | 44 | 66 | 32 | 37 | 82 | 39 | 39 | 66 | 54 | 71 | 11 | 63 | 49 | 100 |
| ro | 1440 | 730 | 710 | 184 | 60 | 115 | 53 | 24 | 55 | 112 | 74 | 20 | 81 | 38 | 64 | 31 | 34 | 73 | 36 | 34 | 59 | 47 | 55 | 10 | 42 | 39 | 100 |
| el | 1302 | 749 | 553 | 175 | 50 | 103 | 52 | 20 | 40 | 107 | 62 | 19 | 64 | 34 | 52 | 27 | 32 | 69 | 34 | 32 | 54 | 36 | 46 | 10 | 42 | 42 | 100 |
| hu | 1566 | 895 | 671 | 200 | 64 | 126 | 60 | 27 | 58 | 125 | 78 | 21 | 87 | 42 | 60 | 31 | 33 | 82 | 38 | 35 | 64 | 52 | 66 | 11 | 59 | 47 | 100 |
| da | 1476 | 881 | 595 | 187 | 66 | 122 | 58 | 27 | 56 | 124 | 74 | 20 | 84 | 39 | 45 | 21 | 18 | 80 | 32 | 34 | 63 | 50 | 67 | 10 | 56 | 43 | 100 |
| fi | 1564 | 924 | 640 | 201 | 64 | 129 | 62 | 27 | 59 | 128 | 75 | 20 | 86 | 40 | 59 | 28 | 33 | 82 | 35 | 37 | 66 | 51 | 65 | 11 | 57 | 49 | 100 |
| nb | 1259 | 622 | 637 | 160 | 50 | 87 | 51 | 21 | 46 | 107 | 58 | 15 | 76 | 33 | 57 | 17 | 13 | 74 | 30 | 27 | 56 | 37 | 50 | 8 | 48 | 38 | 100 |
| sw | 846 | 649 | 197 | 126 | 35 | 62 | 41 | 15 | 25 | 73 | 33 | 13 | 33 | 20 | 29 | 13 | 21 | 49 | 24 | 22 | 41 | 22 | 18 | 7 | 26 | 13 | 85 |

## Method

Only active locale files on each source's current default branch are used for votes. The 2024+ rule refers to wording still present on the current branches fetched for the 2024–2026 collection window. It does not date the first appearance of each word. The full JSON records source revisions, file paths and licences. Locale strings must match an active English message ID in their upstream catalogue.

The English inventory requires the same normalized label in at least two product families. Android and browser catalogues (Chromium and Firefox) count as one family for English selection. CLDR does not count as a product. The `english_families` field in `terms.json` lists those attestations. Within each domain, the builder reserves eligible requested concepts first, then ranks by descending family count and ascending English character count. It keeps one label per recognized concept, skips codes and dimensions, and leaves domain quotas short when eligible copy runs out. Normalization ignores case, terminal punctuation, accelerators, and some British and American spelling differences.

The only single-family exceptions are these generic labels when attested in the OS/browser family: battery, bluetooth, camera, camera access, dark mode, language, light mode, location, location access, microphone, microphone access, notifications, offline, passkey, passkeys, retry, storage, sync, verification code, wi-fi, wifi.

Per locale, an exact English match is tried first, then a limited same-meaning match. Near matches are marked `match: "near"`. Android and Chromium have the highest weights. Different components from the same product share its vote. Each product's weight is split among its attested variants. A selected spelling and all published alternatives have permissive attestations. MPL-2.0 data can contribute votes. Agreement is the selected wording's share of weighted votes. Strong cells have support from at least two independent permissive products, or from a permissive product with weight 3 or higher and no conflicting wording. Other cells need review. Suspected literal translations need a clear source majority, and wording changed to match a term family needs review.

The builder filters product-specific wording and checks available message IDs and descriptions for conflicting meanings. It applies locale-aware initial capitalization and modern Vietnamese tone placement. For terminology families with known head variants, the majority head is used and the displaced wording is recorded in `also`. Cells marked `terminology_adjusted` retain the source votes for the displaced wording. Known literal candidates are marked `literal_risk`. The `avoid` list contains curated variants and detected wording changes for active message IDs. Vietnamese variants such as “Thiết lập”, “Tập tin” and “Đăng kí” are flagged when an attested counterpart supports the preferred spelling. Old tone placements such as “Huỷ” and “Xoá” appear in `avoid` when attested by a source. “Đăng ký” needs two permissive products. Between “Tải về” and “Tải xuống” the current majority of permissive products wins when both forms are available. The history check compares the pinned Android snapshot with its first parent and selected GitHub snapshots with a comparison point 12–80 first-parent commits deep. The full JSON identifies every comparison revision. History coverage is limited. Regional choices, context, and weak cells benefit from review by a speaker of the locale.

### Source audit

| Catalogue | Scope checked |
| --- | --- |
| GitLab | MIT terms for the checked-in `locale/` files, outside the exclusions in the root licence |
| Mattermost | Apache-2.0 at `webapp/channels/LICENSE.txt`, scoped to the Channels web catalogue |
| Zulip | Apache-2.0 web locale JSON, with source message IDs from the current en-GB catalogue |
| Ghost and Docusaurus | MIT, using Ghost’s English source-message keys and Docusaurus’s base translation IDs |
| VS Code | MIT checked for both repositories, with exact module and localize ID matches between the source and language packs |
| Ant Design and Material UI | MIT static locale strings, with Material UI English defaults read from the component implementations |
| Bluesky and Payload | MIT at the repo root for Bluesky and in the two Payload package licence files |
| Gitea, Hoppscotch and Frappe | MIT, using Gitea and Hoppscotch locale keys and matching Frappe PO entries to its current POT |
| Android PermissionController | Apache-2.0, verified at `PermissionController/NOTICE` |
| Penpot | MPL-2.0 votes only, following the same policy as Firefox. |

Signal, Element Web, Nextcloud, Joplin, Immich and AppFlowy were excluded for AGPL scope. Discourse, WooCommerce and Bitwarden were excluded for GPL or commercial scope. React Native and Expo have MIT root licences. No suitable first-party multilingual catalogue with verifiable English IDs was located in either repo.

The compilation and tools are Apache-2.0. Source notices and licences for extracted wording are in [NOTICE](NOTICE).
