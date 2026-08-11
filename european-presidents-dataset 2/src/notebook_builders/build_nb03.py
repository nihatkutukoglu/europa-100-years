from _nb_builder import build_notebook

cells = [
("md", """# 03 — President Details: Biography, Education, Occupation

Builds `data/raw/leaders_raw.csv`, `data/raw/leaders_education_raw.csv`, and
`data/raw/leaders_occupations_raw.csv`, and checks how well they link back
to `presidential_terms_raw.csv` via `leader_id`.

**Honest coverage note:** given the volume of individual-leader research
this implies (314 unique leaders) and the fact that each leader's biography
would require its own separate page fetch, this pass does **not** populate
birth dates, education, or occupation data at scale - the education and
occupation tables are correct-schema empty scaffolds, and `leaders_raw.csv`
has names/IDs only. Per the project's core rule ("doğruluk veri
miktarından daha önemli" - accuracy over quantity), we report this
explicitly here rather than filling these fields with guesses. This is the
single biggest coverage gap to close in a follow-up pass (see the
Prompt-1 end-of-stage summary and README known limitations)."""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd

leaders = pd.read_csv('../data/raw/leaders_raw.csv')
terms = pd.read_csv('../data/raw/presidential_terms_raw.csv')
education = pd.read_csv('../data/raw/leaders_education_raw.csv')
occupations = pd.read_csv('../data/raw/leaders_occupations_raw.csv')

print(f"leaders_raw.csv: {len(leaders)} rows")
print(f"leaders_education_raw.csv: {len(education)} rows")
print(f"leaders_occupations_raw.csv: {len(occupations)} rows")
leaders.head(10)
"""),
("md", "## Referential integrity: every term's leader_id exists in leaders.csv?"),
("code", """orphan_terms = terms[~terms['leader_id'].isin(leaders['leader_id'])]
print(f"Term rows whose leader_id is missing from leaders.csv: {len(orphan_terms)}")
assert len(orphan_terms) == 0, "ID integrity problem between terms and leaders"
print("OK: every presidential_terms_raw.csv row links to a valid leader_id in leaders_raw.csv")
"""),
("md", "## Missing-field percentages (leaders.csv)"),
("code", """missing_pct = (leaders.isna().mean() * 100).round(1).sort_values(ascending=False)
missing_pct
"""),
("md", "## Missing-field percentages (education / occupation coverage, relative to all leaders)"),
("code", """n_leaders = len(leaders)
n_with_education = education['leader_id'].nunique() if len(education) else 0
n_with_occupation = occupations['leader_id'].nunique() if len(occupations) else 0
print(f"Leaders with at least one education record: {n_with_education} / {n_leaders} ({100*n_with_education/n_leaders:.1f}%)")
print(f"Leaders with at least one occupation record: {n_with_occupation} / {n_leaders} ({100*n_with_occupation/n_leaders:.1f}%)")
"""),
("md", "## Terms per country vs. leaders.csv sanity check"),
("code", """summary = terms.groupby('country')['leader_id'].nunique().sort_values(ascending=False)
print(f"Countries/states represented: {len(summary)}")
summary.head(20)
"""),
]

build_notebook(cells, '03_president_details.ipynb')
