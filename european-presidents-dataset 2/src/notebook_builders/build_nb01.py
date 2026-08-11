from _nb_builder import build_notebook

cells = [
("md", """# 01 — Country / Historical-State List (Europe, 1926-2026)

This notebook builds and inspects `data/raw/countries_compiled_raw.csv`: the
list of current European states and historical states/regime-periods that
falls within the project's 1926-2026 window.

**Provenance note:** this sandbox has no scriptable network access to
Wikidata SPARQL or general web APIs (only GitHub/package registries are
reachable from code; Wikipedia is reachable only through an LLM-mediated
fetch tool used interactively, not from this notebook). The country list
was therefore compiled from well-established historical/political record
(state formation/dissolution dates, regime transitions) rather than a single
reproducible SPARQL query. See `src/countries_data.py` for the full
methodology note and `README.md` for the documented scope decisions
(which micro-states, disputed/unrecognized territories, etc. are
included or excluded).
"""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
pd.set_option('display.max_rows', 120)
pd.set_option('display.max_colwidth', 60)

from countries_data import build_countries_df

countries = build_countries_df()
countries.to_csv('../data/raw/countries_compiled_raw.csv', index=False)
print(f"Total rows: {len(countries)}")
countries.head(10)
"""),
("md", "## Current vs. historical states"),
("code", """current = countries[countries['current_country']]
historical = countries[countries['historical_state']]
print(f"Current states/territories: {len(current)}")
print(f"Historical states/regime-periods (1926-2026 window): {len(historical)}")
"""),
("md", "## Republics (have a president) vs. monarchies / other head-of-state types"),
("code", """print("--- head_of_state_type value counts (current states) ---")
print(current['head_of_state_type'].value_counts())
print()
monarchies = current[current['head_of_state_type'].str.contains('Monarch|Pope|Co-Prince', case=False, na=False)]
print(f"\\nCurrent monarchies / non-republican heads of state (no president possible): {len(monarchies)}")
monarchies[['country_name', 'head_of_state_type', 'notes']]
"""),
("code", """republics = current[current['head_of_state_type'].isin(['President'])]
print(f"Current republics with a standard President office: {len(republics)}")
republics[['country_name', 'state_start_date']].sort_values('country_name')
"""),
("md", """## Structurally unusual "presidencies" (flagged, not standard offices)

San Marino (two Captains Regent, 6-month terms) and Switzerland (rotating
one-year ceremonial Federal Council presidency) and Bosnia and Herzegovina
(tripartite rotating Presidency) are documented here but are NOT populated
with full term-by-term data in the presidential_terms table for this pass -
see the Prompt-1 end-of-stage summary for the reasoning (volume vs.
analytical comparability trade-off, especially for San Marino's ~200
six-month terms in the 1926-2026 window)."""),
("code", """unusual = countries[countries['country_name'].isin(['San Marino', 'Switzerland', 'Bosnia and Herzegovina'])]
unusual[['country_name', 'head_of_state_type', 'notes']]
"""),
("md", "## Historical states timeline (regime changes 1926-2026)"),
("code", """historical_sorted = historical.sort_values('state_start_date')
historical_sorted[['country_name', 'state_start_date', 'state_end_date', 'government_form', 'head_of_state_type']]
"""),
("md", "## Total country/state count for this project"),
("code", """print(f"TOTAL rows in countries.csv: {len(countries)}")
print(f"  - current states/territories: {len(current)}")
print(f"  - historical states/regime-periods: {len(historical)}")
print(f"  - of which current republics (president possible): {len(republics)}")
print(f"  - of which current monarchies/other non-republican: {len(monarchies)}")
"""),
]

build_notebook(cells, '01_country_list.ipynb')
