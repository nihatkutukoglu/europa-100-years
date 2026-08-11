"""
Orchestrates Prompt-2 raw data generation:
 - adds selection_method to presidential_terms (data/interim)
 - data/raw/presidential_elections_raw.csv
 - data/raw/term_election_map.csv (including ACTING/SUCCESSION terms, which
   get a map row with election_id=NaN since no election occurred)
"""
import pandas as pd
from selection_method import add_selection_method
from elections_data import build_elections_and_map
from utils import now_iso

RETRIEVED = now_iso()


def main():
    terms = pd.read_csv("../data/raw/presidential_terms_raw.csv")
    countries = pd.read_csv("../data/raw/countries_compiled_raw.csv")
    country_id_lookup = dict(zip(countries["country_name"], countries["country_id"]))

    terms = add_selection_method(terms)

    # mark re-elections: same leader_id appearing more than once, chronologically, within same country
    terms_sorted = terms.sort_values(["leader_id", "term_start"])
    seen = set()
    is_reelection = []
    for _, row in terms_sorted.iterrows():
        key = row["leader_id"]
        is_reelection.append(key in seen)
        seen.add(key)
    terms_sorted["_is_reelection"] = is_reelection
    terms = terms_sorted.sort_index()

    terms.to_csv("../data/interim/presidential_terms_with_selection_method.csv", index=False)
    print(f"presidential_terms_with_selection_method.csv: {len(terms)} rows")
    print(terms["selection_method"].value_counts())

    elections_df, map_df = build_elections_and_map(terms, country_id_lookup)
    elections_df.to_csv("../data/raw/presidential_elections_raw.csv", index=False)
    print(f"\npresidential_elections_raw.csv: {len(elections_df)} rows")

    # add ACTING/SUCCESSION terms to the map with no election_id
    acting_terms = terms[terms["selection_method"].isin(["ACTING", "SUCCESSION"])]
    extra_map_rows = []
    for _, t in acting_terms.iterrows():
        rel = "acting_after" if t["selection_method"] == "ACTING" else "succession_after"
        extra_map_rows.append({
            "term_id": t["term_id"], "election_id": None, "leader_id": t["leader_id"],
            "relationship_type": rel, "confidence": "high",
            "notes": "No election - " + t["selection_method"].lower(),
        })
    extra_map_df = pd.DataFrame(extra_map_rows, columns=map_df.columns)
    full_map_df = pd.concat([map_df, extra_map_df], ignore_index=True)
    full_map_df.to_csv("../data/raw/term_election_map.csv", index=False)
    print(f"term_election_map.csv: {len(full_map_df)} rows")

    print(f"\nTotal terms: {len(terms)}")
    print(f"Terms mapped to an election/selection event: {len(full_map_df)}")
    print(f"Terms with real vote-share data: {(elections_df['verification_status']=='single_source').sum()} election-candidate rows")


if __name__ == "__main__":
    main()
