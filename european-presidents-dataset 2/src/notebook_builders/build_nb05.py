from _nb_builder import build_notebook

cells = [
("md", """# 05 — Parties, Party Families & Ideology

Builds `data/raw/parties_raw.csv`, `data/raw/leader_party_affiliations.csv`,
and the (empty, documented) `data/raw/party_ideology_by_year.csv`.

**Ideology methodology - read before using this notebook's output:**
the project spec requires that Claude NOT produce a left-right ideology
score from its own political judgment, and instead source scores from
academic datasets (Manifesto Project, ParlGov, Chapel Hill Expert Survey,
Party Facts, V-Dem). This sandbox has no network access to any of those
domains, and no GitHub-hosted mirror of their underlying data was found
(checked: their own repos/orgs, and the `Rdatasets` catalog of ~2500
R-package datasets - nothing usable turned up). **Therefore every
`left_right_score_*` field in this project is `NaN`.** This is a
deliberate, rule-compliant gap, not an oversight - see
`src/parties_data.py` for the full reasoning.

What IS populated: `party_family_broad`, a descriptive (not numeric)
classification using standard political-science party-family taxonomy
(e.g., a party is "Christian Democratic" because it is publicly known as
one / belongs to that party-federation tradition - this is closer to
looking up a fact than making a political judgment call).
"""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
pd.set_option('display.max_rows', 100)

from parties_data import build_parties_df, build_affiliations_df

terms = pd.read_csv('../data/interim/presidential_terms_with_selection_method.csv')
countries = pd.read_csv('../data/raw/countries_compiled_raw.csv')
country_id_lookup = dict(zip(countries['country_name'], countries['country_id']))

parties = build_parties_df(terms, country_id_lookup)
parties.to_csv('../data/raw/parties_raw.csv', index=False)
print(f"parties_raw.csv: {len(parties)} rows")

affiliations = build_affiliations_df(terms, parties)
affiliations.to_csv('../data/raw/leader_party_affiliations.csv', index=False)
print(f"leader_party_affiliations.csv: {len(affiliations)} rows")

ideology_cols = ['party_id', 'year', 'left_right_score', 'source', 'notes']
pd.DataFrame(columns=ideology_cols).to_csv('../data/raw/party_ideology_by_year.csv', index=False)
print('party_ideology_by_year.csv: 0 rows (documented gap)')
"""),
("md", "## Party family coverage"),
("code", """print(parties['party_family_broad'].value_counts(dropna=False))
print()
n_classified = parties['party_family_broad'].notna().sum()
n_unknown_or_null = len(parties) - n_classified
print(f"Classified: {n_classified} / {len(parties)} ({100*n_classified/len(parties):.1f}%)")
"""),
("md", "## Independent / non-party leaders"),
("code", """independents = affiliations[affiliations['affiliation_type'] == 'INDEPENDENT']
print(f"Terms held as INDEPENDENT (no party): {len(independents)} / {len(affiliations)} ({100*len(independents)/len(affiliations):.1f}%)")
"""),
("md", "## Parties per country (top 15)"),
("code", """parties.groupby('country').size().sort_values(ascending=False).head(15)
"""),
("md", "## ideology_comparable flag\n\nAuthoritarian/military-installed offices and independents are flagged `ideology_comparable=False` so downstream analysis can exclude them from left-right comparisons, per the project's guidance on regimes where the concept doesn't cleanly apply."),
("code", """print(parties['ideology_comparable'].value_counts(dropna=False))
"""),
]

build_notebook(cells, "05_parties_ideology.ipynb")
