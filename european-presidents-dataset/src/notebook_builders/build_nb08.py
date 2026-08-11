from _nb_builder import build_notebook

cells = [
("md", """# 08 — Exploratory Analysis

Answers the project's research questions **where the current data actually
supports it**, and explicitly marks questions that cannot yet be answered
given this pass's known coverage gaps (education, occupation, and ideology
data are 100% missing - see README). No correlation found here is claimed
to be causal."""),
("code", """import sys
sys.path.insert(0, '../src')
import pandas as pd
import numpy as np
pd.set_option('display.max_columns', 60)
pd.set_option('display.max_rows', 80)

final = pd.read_csv('../data/processed/european_presidential_terms_1926_2026.csv')
final['term_start_year'] = pd.to_numeric(final['term_start'].astype(str).str[:4], errors='coerce')
print(final.shape)
"""),
("md", """## Q1 — Has the average age at inauguration changed over time?

**Cannot be answered in this pass.** `age_at_term_start` is 100% missing
because no leader has a `birth_date` on record (see README known
limitations). Flagging explicitly rather than guessing."""),
("code", """print(f"age_at_term_start non-null: {final['age_at_term_start'].notna().sum()} / {len(final)}")
"""),
("md", "## Q2/Q3/Q5/Q6/Q13 — Education fields, legal-education share, academic-background share, top universities, education vs. election success\n\n**Cannot be answered in this pass** - `education_level`, `main_university`, `main_field_of_study`, and all `*_background` flags are 100% missing (empty scaffold tables, see `data/raw/leaders_education_raw.csv` / `leaders_occupations_raw.csv`)."),
("code", """for col in ['education_level', 'main_university', 'main_field_of_study', 'military_background', 'academic_background', 'legal_background']:
    print(f"{col}: {final[col].notna().sum()} non-null")
"""),
("md", "## Q4 — Has the share of military-background leaders changed over time?\n\n**Cannot be answered from `military_background` (unavailable).** As a partial, much rougher proxy, we can look at how many terms began via APPOINTED/OTHER selection methods with an explicitly military `office_title`/`notes` mention - but this measures *how leaders took power*, not their *career background*, and is not a substitute for the real question."),
("code", """military_installed = final[final['selection_method'].isin(['APPOINTED', 'OTHER'])]
by_decade = military_installed.groupby('decade').size()
print("Terms starting via APPOINTED/OTHER (proxy only, NOT the same as military-background leaders) by decade:")
by_decade
"""),
("md", "## Q7 — How did party family distribution change over time?\n\nThis one IS answerable: `party_family_broad` coverage is 75.5% (246/326)."),
("code", """fam_by_era = pd.crosstab(final['era'], final['party_family_broad'])
fam_by_era
"""),
("md", "## Q8 — How has the left-right axis changed over time?\n\n**Cannot be answered in this pass.** `left_right_score_0_10` is 100% missing - no Manifesto Project / ParlGov / Chapel Hill Expert Survey / Party Facts / V-Dem access was available in this sandbox (see `src/parties_data.py` docstring). Populating this is the top priority for a follow-up pass with real network access."),
("md", "## Q9 — Average winning margin in direct elections\n\nAnswerable only for the 13 curated elections with real vote-share data."),
("code", """direct_with_margin = final[final['winning_margin'].notna()]
print(f"Elections with a computable winning margin: {len(direct_with_margin)}")
print(f"Average winning margin: {direct_with_margin['winning_margin'].mean():.1f} percentage points")
direct_with_margin[['country', 'leader_name', 'term_start', 'vote_share', 'runner_up_vote_share', 'winning_margin']]
"""),
("md", "## Q10 — Has turnout changed over time?\n\n**Very limited data** (only the same 13 curated elections have turnout). Not a reliable trend line - shown for transparency, not as a real finding."),
("code", """to = final[final['turnout'].notna()][['country', 'leader_name', 'term_start_year', 'turnout']].sort_values('term_start_year')
to
"""),
("md", "## Q11 — Relationship between term length and vote share?\n\nToo few overlapping non-null (term_length_years, vote_share) pairs (13 elections) to draw any reliable conclusion - shown descriptively only, no correlation coefficient claimed."),
("code", """both = final[final['term_length_years'].notna() & final['vote_share'].notna()]
print(f"Rows with both fields: {len(both)}")
both[['country', 'leader_name', 'vote_share', 'term_length_years']]
"""),
("md", "## Q12 — Are re-elected leaders' characteristics different?\n\nPartially answerable: we can compare selection method and party family between first-term and re-elected (`term_number > 1`) rows, though sample sizes are small (12 re-election rows)."),
("code", """reelected = final[final['reelection'] == True]
print(f"Re-election term rows: {len(reelected)}")
print(reelected[['country', 'leader_name', 'term_number', 'selection_method', 'party_family_broad']])
"""),
("md", "## Q14 — Leader turnover frequency by country\n\nAnswerable: terms per country / span of years covered."),
("code", """turnover = final.groupby('country').agg(
    n_terms=('term_id', 'count'),
    n_unique_leaders=('leader_id', 'nunique'),
    first_term=('term_start_year', 'min'),
    last_term=('term_start_year', 'max'),
)
turnover['years_span'] = turnover['last_term'] - turnover['first_term']
turnover['avg_years_per_leader'] = (turnover['years_span'] / turnover['n_unique_leaders']).round(1)
turnover.sort_values('n_terms', ascending=False).head(20)
"""),
("md", "## Q15 — How did the dominant political-leader profile change across eras?\n\nAnswerable at the level of selection method and party family mix per era (the two fields with real coverage)."),
("code", """era_profile = final.groupby('era').agg(
    n_terms=('term_id', 'count'),
    pct_direct_election=('directly_elected', 'mean'),
    pct_reelection=('reelection', 'mean'),
    top_party_family=('party_family_broad', lambda s: s.value_counts().idxmax() if s.notna().any() else None),
)
era_profile['pct_direct_election'] = (era_profile['pct_direct_election'] * 100).round(1)
era_profile['pct_reelection'] = (era_profile['pct_reelection'] * 100).round(1)
era_profile
"""),
("md", """## Summary

This first pass can genuinely speak to **who held office, when, how they
were selected, and (partially) which party family they belonged to** - it
cannot yet speak to *why* in terms of education, career background, or
ideological positioning, because that data was out of scope for this
session (see README known limitations). No causal claims are made anywhere
in this notebook; every relationship shown is descriptive/correlational at
most, and several questions are explicitly marked unanswerable rather than
filled with a plausible-looking guess."""),
]

build_notebook(cells, "08_exploratory_analysis.ipynb")
