# Data Dictionary — European Presidents Dataset (1926–2026)

Status: **Prompt 1 complete** (countries, presidential terms, leader roster).
Prompt 2 (elections) and Prompt 3 (parties/ideology/final dataset) tables
will be appended to this file as they are built.

Each entry: `column_name` — description — `data_type` — example — nullable — source.

---

## `data/raw/countries_compiled_raw.csv`

One row per current state or historical state/regime-period relevant to
Europe, 1926–2026.

- `country_id` — stable slug ID — `string` — `country_france` — not nullable — derived
- `country_name` — short working name used throughout the project (disambiguates regime periods, e.g. "Germany (Weimar Republic)") — `string` — `Germany (Weimar Republic)` — not nullable — compiled
- `official_name` — official state name — `string` — `German Reich (Weimar Republic)` — not nullable — compiled
- `iso2` / `iso3` — ISO 3166 country codes (historical entities use non-ISO or defunct codes, e.g. `SU`/`SUN` for the USSR, `CS`/`CSK` for Czechoslovakia) — `string` — `FR` / `FRA` — not nullable — ISO 3166 / common historical convention
- `current_country` — is this a currently-existing state? — `bool` — `True` — not nullable — derived
- `historical_state` — is this a defunct historical state/regime period? — `bool` — `True` — not nullable — derived
- `state_start_date` / `state_end_date` — state or regime-period boundary dates; `state_end_date` is `NaN` for current states — `date (YYYY-MM-DD)` — `1918-11-14` — end date nullable — compiled, spot-checked against Wikipedia
- `government_form` — free-text regime description — `string` — `federal republic` — nullable — compiled
- `head_of_state_type` — `President`, `Monarch`, `Pope`, `Presidency (tripartite)`, `Captains Regent (2)`, `Co-Princes (2)`, etc. — `string` — not nullable — compiled
- `source_name`, `source_url`, `retrieved_at`, `verification_status`, `notes` — standard provenance fields (see below)

## `data/raw/presidential_terms_raw.csv`

One row per presidential/head-of-state **term** (a re-elected or returning
leader has multiple rows).

- `term_id` — stable slug ID — `string` — not nullable — derived
- `leader_id` — FK to `leaders_raw.csv` — `string` — not nullable — derived
- `wikidata_id` — Wikidata QID — `string` — always `NaN` in this pass (no Wikidata access in this sandbox) — nullable
- `leader_name` — full name as commonly rendered in English-language sources — `string` — not nullable
- `country_id` — FK to `countries_compiled_raw.csv` — `string` — not nullable
- `country` — same working name as `country_name` in countries table — `string` — not nullable
- `office_title` — exact office held (varies: `President`, `Chairman of the State Council`, `Reichspräsident`, etc. — deliberately NOT normalized here, so authoritarian-era "president-equivalent" offices are distinguishable from constitutional presidencies) — `string` — not nullable
- `term_start` / `term_end` — **variable precision**: `YYYY-MM-DD`, `YYYY-MM`, or `YYYY`, reflecting genuine source confidence (no day was invented where unknown); `term_end` is `NaN`/blank for the current officeholder — `string (partial date)` — nullable (end only)
- `term_number` — ordinal term number for repeat officeholders — `int` — **not yet populated** (100% missing in this pass; trivial to derive in the Prompt-3 cleaning stage from `leader_id` + chronological order, deferred to avoid asserting it before final dedup)
- `acting` / `interim` — flags for non-permanent officeholders — `bool` — not nullable
- `political_party` — party name as commonly rendered in English-language sources, or `Independent` — `string` — nullable (0% missing in this pass, but genuinely `Independent`/party-less leaders exist)
- `party_wikidata_id` — always `NaN` in this pass
- `source_name`, `source_url`, `retrieved_at`, `verification_status` — see provenance section below
- `notes` — free text (resignations, deaths in office, controversies, scope caveats)

Fields prepared but not yet in the raw CSV (computed in `notebooks/02_presidents_wikidata.ipynb` and written to `data/interim/presidential_terms_with_precision.csv`): `_start_prec`, `_end_prec` (date precision flags), `days_in_office` (only computed where both start and end are day-precision, to avoid false precision).

## `data/raw/leaders_raw.csv`

One row per unique leader (deduplicated across terms).

- `leader_id` — FK — `string` — not nullable
- `leader_name` — `string` — not nullable
- `wikidata_id`, `birth_date`, `death_date`, `gender`, `place_of_birth`, `country_of_birth`, `nationality`, `occupation_raw` — **100% missing in this pass** (see Known Limitations in README — individual biography research was out of scope for Prompt 1 given the volume of per-leader lookups it implies)
- `source_name`, `source_url`, `retrieved_at` — provenance

## `data/raw/leaders_education_raw.csv` / `data/raw/leaders_occupations_raw.csv`

Correct-schema **empty scaffolds** (0 rows) — see README known limitations.
Columns match the specification exactly so a future pass can populate them
without a schema change:

- `leaders_education_raw.csv`: `leader_id, institution, institution_wikidata_id, education_level, field_of_study, degree, graduation_year, source_name, source_url, retrieved_at`
- `leaders_occupations_raw.csv`: `leader_id, occupation_raw, occupation_wikidata_id, source_name, source_url, retrieved_at, military_background, academic_background, legal_background, business_background, civil_service_background`

---

## Provenance fields (used across all tables)

- `source_name` — human-readable source description. Two patterns appear in this pass:
  - `"Wikipedia (fetched via LLM-mediated tool)"` — the row was extracted from a live Wikipedia fetch in this session (exact `source_url` given per row)
  - A longer note explaining the row was **compiled from established historical/political record** because the Wikipedia table did not extract cleanly via the available tool — these rows were NOT independently re-verified against a second source in this pass
- `source_url` — best-available source link (Wikipedia page)
- `retrieved_at` — UTC ISO-8601 timestamp of when this pipeline run compiled the row
- `verification_status` — `verified | single_source | conflicting | missing`. **Every row in this pass is `single_source`** — nothing has been cross-checked against a second independent source yet (this is an honest baseline, not a claim of full verification)

---

## `data/raw/presidential_elections_raw.csv` (Prompt 2)

One row per candidate per election/selection-event (candidate-level; a
winner and, where known, a runner-up).

- `election_id`, `country_id`, `country`, `election_date`, `election_year`, `election_type` — identifiers
- `selection_method` — see below
- `round` — number of rounds the election had (only populated for the curated vote-data subset)
- `candidate_leader_id`, `candidate_name`, `candidate_party` — candidate identity
- `votes_received`, `vote_share`, `total_valid_votes`, `total_votes_cast`, `registered_voters`, `turnout` — numeric election metrics; **populated for only 13 elections (26 candidate rows) in this pass** — a curated, high-confidence subset of well-known 21st-century direct elections. All other rows have these `NaN` (never `0` for a non-popularly-elected officeholder, per project rule)
- `won`, `runner_up`, `runner_up_vote_share` — outcome fields
- `source_name`, `source_url`, `retrieved_at`, `verification_status`, `notes` — provenance; `verification_status='missing'` on placeholder rows (correct classification, no numeric data), `'single_source'` on the curated vote-data rows

## `data/raw/term_election_map.csv` (Prompt 2)

One row per `presidential_terms_raw.csv` row (326 total - every term is mapped).

- `term_id`, `election_id` (NaN for ACTING/SUCCESSION terms - no election occurred), `leader_id`
- `relationship_type` — `elected_in | re_elected_in | appointed_after | acting_after | succession_after`
- `confidence` — `high` (curated vote-data elections, or unambiguous acting/succession cases) or `medium` (placeholder elections without vote data)

## `selection_method` field (added to `presidential_terms` in Prompt 2)

Classified using country-level constitutional defaults (with date cutoffs
for countries whose selection system changed over time) plus documented
row-level exceptions for irregular transitions (coups, military
installations, deaths-in-office). See `src/selection_method.py` for the
full rule set. Compiled from constitutional/political-history knowledge,
not fetched per-row — `verification_status='single_source'`.

---

## `data/raw/parties_raw.csv` (Prompt 3)

One row per distinct (country, party-name) pair observed in the terms data.

- `party_id`, `party_wikidata_id` (always `NaN`), `party_name`, `party_name_english`, `country_id`, `country`, `party_abbreviation`, `founded_date`, `dissolved_date` — identity (most of the latter fields NaN — not researched per-party in this pass)
- `party_family_broad` — descriptive classification (`Social Democratic`, `Christian Democratic`, `Communist`, `Liberal`, `Conservative`, `Right`, `Left`, `Agrarian`, `Green`, `Nationalist`, `Unknown`, or `NaN` for `Independent`) using standard political-science taxonomy — compiled, not fetched; `"Unknown"` used explicitly rather than guessing when the compiler was not confident
- `party_family_detailed` — always `NaN` in this pass
- `ideology_raw`, `political_position_raw`, `left_right_score_raw`, `left_right_scale_raw`, `left_right_score_0_10`, `ideology_source`, `ideology_year` — **always `NaN` for every party in this pass.** No Manifesto Project / ParlGov / Chapel Hill Expert Survey / Party Facts / V-Dem access was available in this sandbox (all their domains are network-unreachable, and no usable GitHub mirror of their underlying data was found). Per the project's explicit rule, Claude does not substitute its own political judgment for a missing academic score. This is the single biggest scope gap in Prompt 3 — see README.
- `ideology_comparable` — `False` for `Independent` candidates and for military/authoritarian-installed offices; `True` otherwise (signals downstream analysis to exclude the former from left-right comparisons even once ideology data exists)
- `source_name`, `source_url`, `retrieved_at`, `verification_status`

## `data/raw/leader_party_affiliations.csv` (Prompt 3)

One row per term (326 rows) — in this pass, affiliation is derived
1:1 from the term's own `political_party` field (does not independently
research party changes outside term dates, e.g. a leader who joined a
different party after leaving office).

- `leader_id`, `party_id` (`NaN` for `Independent`), `start_date`, `end_date`, `affiliation_type` (`MEMBER` | `INDEPENDENT` | `UNKNOWN`), `source_name`, `source_url`, `verification_status`

## `data/raw/party_ideology_by_year.csv` (Prompt 3)

**Empty scaffold (0 rows), correct schema** (`party_id, year, left_right_score, source, notes`) — see the ideology note above. Ready to be populated in a follow-up pass with real academic-source access.

## `data/processed/european_presidential_terms_1926_2026.csv` (Prompt 3 — FINAL TABLE)

326 rows (one per presidential term) × 54 columns. Combines every table
above via `term_id`/`leader_id`/`country_id`/`party_id`/`election_id`
joins. See `src/build_prompt3.py` for the exact merge logic. Derived
analytical columns and how they're computed:

- `days_in_office` — only computed where both `term_start` and `term_end` are day-precision (avoids false precision); 291/326 populated
- `term_number` — sequential count per `leader_id` in chronological order
- `term_length_years` — `(term_end or 2026-08-09) − term_start`, in years; uses "today" for still-serving leaders
- `decade` — `floor(term_start_year / 10) * 10`, e.g. `1980s`
- `era` — one of `1926-1945 | 1946-1969 | 1970-1989 | 1990-2009 | 2010-2026`, per the project's suggested periodization
- `reelection` — `term_number > 1`
- `directly_elected` — `selection_method == 'DIRECT_POPULAR_VOTE'`
- `winning_margin` — `vote_share − runner_up_vote_share` (only where both exist — 13 rows)
- `age_group_at_term_start`, `education_category`, `occupation_category` — always `NaN` in this pass (depend on unavailable `age_at_term_start`/`education_level`/`primary_occupation`)
- `source_count` — `1` throughout (every field in this pass traces to a single source lineage — no row has been independently corroborated by 2+ sources yet)

## Provenance-field summary across the whole project

`verification_status` values actually used in this pass: `single_source`
(the overwhelming majority — one source per fact, not cross-checked) and
`missing` (field/row correctly identified as applicable but no value
obtained). **`verified` and `conflicting` are not used anywhere in this
pass** — `verified` was never claimed because nothing was cross-checked
against a second independent source, and `conflicting` never arose because
no second source was consulted to conflict with the first. Both are
legitimate values for a follow-up pass with broader source access.

## Environment / methodology caveat (applies to the whole project)

This sandbox environment has no scriptable network access to Wikidata's
SPARQL endpoint or to general web domains — only GitHub and package
registries are reachable from Python/bash, and Wikipedia is reachable only
through an LLM-mediated fetch tool used interactively (not from a
reproducible script). This is a deviation from the original project
specification (which called for a scriptable, reproducible Wikidata SPARQL
pipeline), documented here and in the README rather than hidden. See
`src/countries_data.py` and `src/presidents_data.py` module docstrings for
the full methodology notes.
