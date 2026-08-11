from _nb_builder import build_notebook

cells = [
("md", """# 02 — Presidents / Heads of State (1926-2026)

Builds `data/raw/presidential_terms_raw.csv` and inspects it: raw term-level
records for European presidents and equivalent heads-of-state offices.

**Collection method (adapted from the original SPARQL-based plan):** this
sandbox cannot reach Wikidata's SPARQL endpoint or general web domains from
code. Data was collected in two ways (see `src/presidents_data.py` and
`src/presidents_data_2.py` for full detail and per-country source URLs):

1. Live Wikipedia pages fetched via an LLM-mediated fetch tool where the
   page's table rendered into clean, parseable text (France, Italy, Ireland,
   Greece, Germany's post-1949 Bundespräsidenten, Turkey, Spain's Second
   Republic/Franco period, Russia).
2. Where that failed (roughly half of the pages attempted - Wikipedia's
   large collapsible history tables often do not convert cleanly for the
   fetch tool), terms were compiled from well-established historical record
   and marked accordingly.

Every row carries `verification_status='single_source'` in this pass -
nothing has been cross-checked against a second independent source yet.
No row asserts a date the compiler was not reasonably confident about;
uncertain day-level precision is simply omitted (see the `term_start`/
`term_end` columns - some are `YYYY-MM-DD`, others `YYYY-MM` or `YYYY`).
"""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
pd.set_option('display.max_rows', 150)
pd.set_option('display.max_colwidth', 50)

from countries_data import build_countries_df
from presidents_data import build_terms_df, TERMS
from presidents_data_2 import TERMS_2

TERMS.extend(TERMS_2)

countries = build_countries_df()
country_id_lookup = dict(zip(countries['country_name'], countries['country_id']))
terms = build_terms_df(country_id_lookup)
terms.to_csv('../data/raw/presidential_terms_raw.csv', index=False)
print(f"Total term records: {len(terms)}")
terms.head(10)
"""),
("md", "## How many terms / how many unique leaders"),
("code", """print(f"Total presidential-term rows: {len(terms)}")
print(f"Unique leaders (by leader_id): {terms['leader_id'].nunique()}")
print(f"Unique countries/states with at least one term record: {terms['country'].nunique()}")
"""),
("md", "## Terms by country"),
("code", """by_country = terms.groupby('country').size().sort_values(ascending=False)
by_country
"""),
("md", "## Countries/states in countries.csv with NO term data found"),
("code", """all_states = set(countries['country_name'])
covered = set(terms['country'].unique())
missing = sorted(all_states - covered)
print(f"{len(missing)} states/entities have no term record.")
for m in missing:
    row = countries[countries['country_name'] == m].iloc[0]
    print(f" - {m:45s} | head_of_state_type={row['head_of_state_type']}")
"""),
("md", """Nearly all of these are monarchies, the Pope, co-princes, Soviet-era
union republics with no separate head of state, or Nazi-annexed/occupied
territories with no independent head of state - i.e. they are *correctly*
absent, not a data-collection failure. The exceptions worth flagging as
real gaps are **San Marino** and **Switzerland** (structurally unusual
presidencies, deliberately excluded from term-level detail - see notebook
01) and **Spain** post-1975 (monarchy; the Second Republic period 1931-1939
IS covered under `Spain (Second Republic)`)."""),
("md", "## Suspicious / duplicate record check"),
("code", """dup_ids = terms[terms.duplicated('term_id', keep=False)]
print(f"Duplicate term_id rows: {len(dup_ids)}")

# Same leader, same country, overlapping raw term_start values (potential accidental duplicates)
dup_check = terms.groupby(['country', 'leader_name', 'term_start']).size()
suspicious = dup_check[dup_check > 1]
print(f"Exact (country, leader, term_start) duplicates: {len(suspicious)}")
suspicious
"""),
("md", "## Acting / interim terms"),
("code", """print(f"Acting terms: {terms['acting'].sum()}")
print(f"Interim terms: {terms['interim'].sum()}")
terms[terms['acting'] | terms['interim']][['country', 'leader_name', 'term_start', 'term_end', 'notes']]
"""),
("md", "## Date-quality / days_in_office computation (fields prepared for later cleaning stage)"),
("code", """import re

def parse_date_precision(s):
    if s is None or (isinstance(s, float) and pd.isna(s)):
        return None, None
    s = str(s)
    if re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", s):
        return pd.Timestamp(s), 'day'
    if re.fullmatch(r"\\d{4}-\\d{2}", s):
        return pd.Timestamp(s + '-01'), 'month'
    if re.fullmatch(r"\\d{4}", s):
        return pd.Timestamp(s + '-01-01'), 'year'
    return None, None

starts = terms['term_start'].apply(parse_date_precision)
ends = terms['term_end'].apply(parse_date_precision)
terms['_start_ts'] = [t[0] for t in starts]
terms['_start_prec'] = [t[1] for t in starts]
terms['_end_ts'] = [t[0] for t in ends]
terms['_end_prec'] = [t[1] for t in ends]

# days_in_office only computed where BOTH start and end are day-precision (avoid false precision)
mask = (terms['_start_prec'] == 'day') & (terms['_end_prec'] == 'day')
terms['days_in_office'] = pd.NA
terms.loc[mask, 'days_in_office'] = (terms.loc[mask, '_end_ts'] - terms.loc[mask, '_start_ts']).dt.days

print(f"Terms with day-precision on both start & end (days_in_office computable): {mask.sum()} / {len(terms)}")
print(f"Terms still ongoing (no end date - 'present'): {terms['term_end'].isna().sum()}")
terms[['country', 'leader_name', 'term_start', 'term_end', 'days_in_office']].head(15)
"""),
("md", "## Term start date precision distribution"),
("code", """print("term_start precision:")
print(terms['_start_prec'].value_counts(dropna=False))
"""),
("md", "## Save interim file with derived date/precision columns (raw file itself is untouched)"),
("code", """terms.drop(columns=['_start_ts', '_end_ts']).to_csv('../data/interim/presidential_terms_with_precision.csv', index=False)
print("wrote ../data/interim/presidential_terms_with_precision.csv")
"""),
]

build_notebook(cells, '02_presidents_wikidata.ipynb')
