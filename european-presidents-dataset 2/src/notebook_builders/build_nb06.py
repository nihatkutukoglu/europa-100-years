from _nb_builder import build_notebook

cells = [
("md", """# 06 — Data Cleaning & Final Dataset Assembly

Runs the full Prompt-3 pipeline (`src/build_prompt3.py`): builds
`parties_raw.csv`, `leader_party_affiliations.csv`, the empty
`party_ideology_by_year.csv` scaffold, standardized `data/processed/*`
copies of every normalized table, and the final wide table
`data/processed/european_presidential_terms_1926_2026.csv`.

**Cleaning operations applied** (raw files in `data/raw/` are never
modified - all cleaning happens on copies written to `data/interim/` and
`data/processed/`):
- Country/leader name whitespace normalization
- `term_id` de-duplication (0 duplicates found - the term IDs are
  constructed to be unique by design, this is a defensive check)
- `term_number` computed as a per-leader sequential count in chronological
  order (previously 100% missing in the raw table)
- `days_in_office` carried over from the Prompt-2 precision-aware
  computation (only where both start and end dates are day-precision)
- Party linkage: each term's free-text `political_party` string is matched
  to a `party_id` in `parties_raw.csv` (built from the same distinct
  strings, so linkage is exact by construction)
- Derived analytical fields: `decade`, `era`, `term_length_years`,
  `reelection`, `directly_elected`, `winning_margin`

**NOT done in this pass** (left NaN, documented, not guessed):
`age_at_term_start` (needs `birth_date`, unavailable), education/occupation
categories (unavailable), `left_right_score_*` (no reachable academic
ideology source in this sandbox - see `src/parties_data.py`).
"""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
pd.set_option('display.max_columns', 60)
pd.set_option('display.max_rows', 60)

from build_prompt3 import main as run_prompt3
final, terms_clean, parties, affiliations, elections, countries, leaders = run_prompt3()
"""),
("md", "## Final table shape & columns"),
("code", """print(final.shape)
list(final.columns)
"""),
("md", "## Party affiliation dates vs. term dates - sanity check"),
("code", """# every affiliation row was built positionally 1:1 from terms_clean (same row order,
# see src/parties_data.py:build_affiliations_df), so compare by position rather than
# a leader_id merge (a leader_id merge would fan out for leaders with 2+ terms and
# produce false mismatches - that is a check-logic artifact, not a data issue)
aff_reset = affiliations.reset_index(drop=True)
terms_reset = terms_clean.reset_index(drop=True)
mismatch = (aff_reset['start_date'].astype(str) != terms_reset['term_start'].astype(str)).sum()
print(f"Affiliation/term start-date mismatches (positional comparison): {mismatch} (expected 0)")
"""),
("md", "## Acting/interim record check"),
("code", """acting_check = terms_clean[terms_clean['acting'] | terms_clean['interim']]
print(f"{len(acting_check)} acting/interim terms retained with selection_method='ACTING'")
assert (acting_check['selection_method'] == 'ACTING').all(), "acting/interim rows must be classified ACTING"
print("OK")
"""),
("md", "## Country / party ID consistency"),
("code", """orphan_country = final[~final['country_id'].isin(countries['country_id'])]
print(f"Rows with a country_id not present in countries.csv: {len(orphan_country)}")

party_ids_in_final = final['party_id'].dropna().unique()
orphan_party = set(party_ids_in_final) - set(parties['party_id'])
print(f"party_ids in final table not present in parties.csv: {len(orphan_party)}")
"""),
("md", "## Preview of the final dataset"),
("code", """final.head(15)
"""),
]

build_notebook(cells, "06_data_cleaning.ipynb")
