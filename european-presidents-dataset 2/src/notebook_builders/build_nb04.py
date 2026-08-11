from _nb_builder import build_notebook

cells = [
("md", """# 04 — Presidential Elections, Vote Shares & Selection Methods

Builds `data/raw/presidential_elections_raw.csv` and `data/raw/term_election_map.csv`,
and runs the data-quality checks required by the project spec.

**Method:** every term in `presidential_terms_raw.csv` is classified into a
`selection_method` (DIRECT_POPULAR_VOTE / PARLIAMENTARY_VOTE /
ELECTORAL_COLLEGE / APPOINTED / ACTING / SUCCESSION / OTHER / UNKNOWN) using
country-level constitutional defaults (with date cutoffs for countries whose
system changed) plus documented row-level exceptions for irregular
transitions (coups, military installations, etc.) - see
`src/selection_method.py`. This classification is compiled from general
constitutional/political-history knowledge, not fetched per-row, so
`verification_status='single_source'` throughout.

For actual vote totals/shares/turnout, a curated subset of ~13 well-known,
high-confidence 21st-century direct elections carry real numbers (winner +
runner-up). All other elections get a placeholder record (so
`selection_method` and `term_election_map` linkage are never silently
dropped) but with `votes_received`/`vote_share`/`turnout` left as `NaN` -
per the project rule, nothing here is a guessed vote count.
"""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
pd.set_option('display.max_rows', 100)

from selection_method import add_selection_method
from elections_data import build_elections_and_map

terms = pd.read_csv('../data/raw/presidential_terms_raw.csv')
countries = pd.read_csv('../data/raw/countries_compiled_raw.csv')
country_id_lookup = dict(zip(countries['country_name'], countries['country_id']))

terms = add_selection_method(terms)
terms_sorted = terms.sort_values(['leader_id', 'term_start'])
seen = set(); is_reelection = []
for _, row in terms_sorted.iterrows():
    is_reelection.append(row['leader_id'] in seen); seen.add(row['leader_id'])
terms_sorted['_is_reelection'] = is_reelection
terms = terms_sorted.sort_index()

elections, term_map = build_elections_and_map(terms, country_id_lookup)
print(f"Elections/selection-event rows (candidate-level): {len(elections)}")
print(f"Unique election_ids: {elections['election_id'].nunique()}")
print(f"term_election_map rows (terms): {len(terms)}")
elections.head(10)
"""),
("md", "## Selection method distribution"),
("code", """print(terms['selection_method'].value_counts())
print()
print("As % of all terms:")
(terms['selection_method'].value_counts(normalize=True) * 100).round(1)
"""),
("md", "## Data quality checks"),
("code", """issues = {}

# duplicate election IDs (should only appear once per unique election, multiple candidate rows OK)
issues['duplicate_election_ids_with_same_candidate'] = int(elections.duplicated(['election_id', 'candidate_name']).sum())

# duplicate candidate rows
issues['duplicate_candidate_rows'] = int(elections.duplicated(['election_id', 'candidate_name', 'candidate_leader_id']).sum())

# vote_share out of [0,100]
vs = elections['vote_share'].dropna()
issues['vote_share_lt_0'] = int((vs < 0).sum())
issues['vote_share_gt_100'] = int((vs > 100).sum())

# negative vote counts
vr = elections['votes_received'].dropna()
issues['negative_votes_received'] = int((vr < 0).sum())

# turnout out of [0,100]
to = elections['turnout'].dropna()
issues['turnout_lt_0'] = int((to < 0).sum())
issues['turnout_gt_100'] = int((to > 100).sum())

# election date outside project range (1926-2026) where a real date is given
ed = pd.to_datetime(elections['election_date'], errors='coerce')
issues['election_date_outside_1926_2026'] = int(((ed.dt.year < 1926) | (ed.dt.year > 2026)).sum())

# multiple winners in the same round of the same election
winners_per_election = elections[elections['won'] == True].groupby('election_id').size()
issues['elections_with_multiple_winners'] = int((winners_per_election > 1).sum())

# presidential term without identifiable selection method
issues['terms_with_UNKNOWN_selection_method'] = int((terms['selection_method'] == 'UNKNOWN').sum())

# direct election winner without ANY election record
direct_terms = set(terms[terms['selection_method'] == 'DIRECT_POPULAR_VOTE']['term_id'])
mapped_terms = set(term_map['term_id'])
issues['direct_election_terms_missing_from_map'] = len(direct_terms - mapped_terms)

for k, v in issues.items():
    flag = 'OK' if v == 0 else f'CHECK ({v})'
    print(f"{k:50s}: {flag}")
"""),
("md", "## Winner without vote data, where vote data should exist (direct elections only)"),
("code", """direct_winners = elections[(elections['selection_method'] == 'DIRECT_POPULAR_VOTE') & (elections['won'] == True)]
missing_votes = direct_winners[direct_winners['vote_share'].isna()]
print(f"Direct-election winning terms with NO vote_share on record: {len(missing_votes)} / {len(direct_winners)} ({100*len(missing_votes)/len(direct_winners):.1f}%)")
print("(These are correctly classified as direct popular vote, but specific vote totals were not obtained in this pass - see README.)")
"""),
("md", "## Coverage summary"),
("code", """n_terms = len(terms)
n_elections_countries = elections['country'].nunique()
n_direct = (terms['selection_method'] == 'DIRECT_POPULAR_VOTE').sum()
n_parl = (terms['selection_method'] == 'PARLIAMENTARY_VOTE').sum()
n_ec = (terms['selection_method'] == 'ELECTORAL_COLLEGE').sum()
n_nonelection = terms['selection_method'].isin(['ACTING', 'APPOINTED', 'OTHER', 'SUCCESSION']).sum()

print(f"Total presidential terms: {n_terms}")
print(f"  Direct popular vote: {n_direct} ({100*n_direct/n_terms:.1f}%)")
print(f"  Parliamentary vote: {n_parl} ({100*n_parl/n_terms:.1f}%)")
print(f"  Electoral college: {n_ec} ({100*n_ec/n_terms:.1f}%)")
print(f"  Non-election (acting/appointed/other/succession): {n_nonelection} ({100*n_nonelection/n_terms:.1f}%)")
print()
print(f"Terms with a term_election_map row: {terms['term_id'].isin(term_map['term_id']).sum()} / {n_terms} (100% by construction)")
print(f"Election-candidate rows with real vote_share: {elections['vote_share'].notna().sum()} / {len(elections)}")
print(f"Election-candidate rows with real turnout: {elections['turnout'].notna().sum()} / {len(elections)}")
print()
missing_by_country = terms[terms['selection_method']=='DIRECT_POPULAR_VOTE'].merge(
    elections[elections['won']][['country','vote_share']], on='country', how='left'
).groupby('country')['vote_share'].apply(lambda s: s.isna().mean()*100).sort_values(ascending=False)
print("Countries with direct elections, % of those terms missing vote_share data (top 15):")
missing_by_country.head(15)
"""),
("md", "## Conflicting data"),
("code", """conflicting = elections[elections['verification_status'] == 'conflicting']
print(f"Elections flagged as conflicting in this pass: {len(conflicting)}")
print("(None found - no two-source conflicts were encountered, since most data in this pass comes from a single compiled/recalled source rather than genuinely cross-referencing two independent sources.)")
"""),
("md", "## Save outputs"),
("code", """terms.to_csv('../data/interim/presidential_terms_with_selection_method.csv', index=False)
elections.to_csv('../data/raw/presidential_elections_raw.csv', index=False)
term_map_final = term_map.copy()
acting_terms = terms[terms['selection_method'].isin(['ACTING', 'SUCCESSION'])]
extra = []
for _, t in acting_terms.iterrows():
    rel = 'acting_after' if t['selection_method']=='ACTING' else 'succession_after'
    extra.append({'term_id': t['term_id'], 'election_id': None, 'leader_id': t['leader_id'],
                   'relationship_type': rel, 'confidence': 'high', 'notes': 'No election - ' + t['selection_method'].lower()})
term_map_final = pd.concat([term_map_final, pd.DataFrame(extra)], ignore_index=True)
term_map_final.to_csv('../data/raw/term_election_map.csv', index=False)
print('Saved presidential_elections_raw.csv, term_election_map.csv, and interim terms-with-selection-method file.')
"""),
]

build_notebook(cells, "04_elections.ipynb")
