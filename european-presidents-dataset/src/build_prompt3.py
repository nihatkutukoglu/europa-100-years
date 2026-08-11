"""
Orchestrates Prompt-3 raw + processed data generation:
 - data/raw/parties_raw.csv
 - data/raw/leader_party_affiliations.csv
 - data/raw/party_ideology_by_year.csv (empty scaffold - see parties_data.py docstring)
 - data/processed/*.csv (normalized tables, cleaned/standardized copies)
 - data/processed/european_presidential_terms_1926_2026.csv (final wide table)
"""
import numpy as np
import pandas as pd
from parties_data import build_parties_df, build_affiliations_df
from utils import now_iso

RETRIEVED = now_iso()


def clean_leader_name(name):
    return " ".join(str(name).split())


def main():
    terms = pd.read_csv("../data/interim/presidential_terms_with_selection_method.csv")
    precision = pd.read_csv("../data/interim/presidential_terms_with_precision.csv")
    terms = terms.merge(precision[["term_id", "days_in_office"]], on="term_id", how="left")
    countries = pd.read_csv("../data/raw/countries_compiled_raw.csv")
    leaders = pd.read_csv("../data/raw/leaders_raw.csv")
    education = pd.read_csv("../data/raw/leaders_education_raw.csv")
    occupations = pd.read_csv("../data/raw/leaders_occupations_raw.csv")
    elections = pd.read_csv("../data/raw/presidential_elections_raw.csv")
    term_map = pd.read_csv("../data/raw/term_election_map.csv")

    country_id_lookup = dict(zip(countries["country_name"], countries["country_id"]))

    # ---- parties & affiliations ----
    parties = build_parties_df(terms, country_id_lookup)
    parties.to_csv("../data/raw/parties_raw.csv", index=False)
    print(f"parties_raw.csv: {len(parties)} rows")

    affiliations = build_affiliations_df(terms, parties)
    affiliations.to_csv("../data/raw/leader_party_affiliations.csv", index=False)
    print(f"leader_party_affiliations.csv: {len(affiliations)} rows")

    ideology_cols = ["party_id", "year", "left_right_score", "source", "notes"]
    pd.DataFrame(columns=ideology_cols).to_csv("../data/raw/party_ideology_by_year.csv", index=False)
    print("party_ideology_by_year.csv: 0 rows (scaffold - no academic ideology source reachable in this sandbox)")

    # ---- cleaning: standardize names/dates, dedupe ----
    terms_clean = terms.copy()
    terms_clean["leader_name"] = terms_clean["leader_name"].apply(clean_leader_name)
    terms_clean["country"] = terms_clean["country"].apply(clean_leader_name)
    before = len(terms_clean)
    terms_clean = terms_clean.drop_duplicates(subset=["term_id"])
    after = len(terms_clean)
    print(f"\nDuplicate term_id rows removed in cleaning: {before - after}")

    # term_number: sequential count per leader_id across their career, chronological
    terms_clean = terms_clean.sort_values(["leader_id", "term_start"])
    terms_clean["term_number"] = terms_clean.groupby("leader_id").cumcount() + 1
    terms_clean = terms_clean.sort_index()

    # write processed/normalized copies (same content, standardized, in data/processed/)
    countries.to_csv("../data/processed/countries.csv", index=False)
    leaders.to_csv("../data/processed/leaders.csv", index=False)
    terms_clean.drop(columns=[c for c in ["_start_prec", "_end_prec", "_is_reelection"] if c in terms_clean.columns]) \
        .to_csv("../data/processed/presidential_terms.csv", index=False)
    education.to_csv("../data/processed/leaders_education.csv", index=False)
    occupations.to_csv("../data/processed/leaders_occupations.csv", index=False)
    elections.to_csv("../data/processed/presidential_elections.csv", index=False)
    parties.to_csv("../data/processed/parties.csv", index=False)
    affiliations.to_csv("../data/processed/leader_party_affiliations.csv", index=False)
    pd.DataFrame(columns=ideology_cols).to_csv("../data/processed/party_ideology_by_year.csv", index=False)
    term_map.to_csv("../data/processed/term_election_map.csv", index=False)
    print("Wrote normalized tables to data/processed/")

    # ---- FINAL WIDE TABLE ----
    df = terms_clean.copy()

    # party info
    party_lookup = parties.set_index("party_id")[["party_family_broad", "party_name"]]
    aff = affiliations.copy()
    aff_by_leader_term = aff.merge(df[["leader_id", "term_id", "term_start", "term_end"]], on="leader_id", how="right")
    # simplest 1:1 mapping: this term's own political_party field already gives party name;
    # attach party_id via (country, political_party) lookup already built into parties
    party_id_by_name = {}
    for _, p in parties.iterrows():
        party_id_by_name[(p["country"], p["party_name"])] = p["party_id"]
    df["party_id"] = df.apply(lambda r: party_id_by_name.get((r["country"], r["political_party"])), axis=1)
    df["party_name"] = df["political_party"]
    df["party_family_broad"] = df["party_id"].map(parties.set_index("party_id")["party_family_broad"])
    df["party_family_detailed"] = None

    # ideology (all NaN - documented)
    df["left_right_score_raw"] = np.nan
    df["left_right_scale_raw"] = None
    df["left_right_score_0_10"] = np.nan
    df["ideology_source"] = None
    df["ideology_year"] = np.nan
    df["ideology_comparable"] = df["party_id"].map(parties.set_index("party_id")["ideology_comparable"])

    # leader bio (all NaN - documented gap)
    for col in ["birth_date", "gender", "place_of_birth", "nationality"]:
        df[col] = df["leader_id"].map(leaders.set_index("leader_id")[col]) if col in leaders.columns else np.nan
    df["age_at_term_start"] = np.nan  # birth_date unavailable for all leaders in this pass

    # education/occupation (all NaN - empty scaffolds)
    df["education_level"] = np.nan
    df["main_university"] = np.nan
    df["main_field_of_study"] = np.nan
    df["degree"] = np.nan
    df["primary_occupation"] = np.nan
    df["military_background"] = np.nan
    df["academic_background"] = np.nan
    df["legal_background"] = np.nan
    df["business_background"] = np.nan

    # election linkage
    winners = elections[elections["won"] == True][["election_id", "candidate_leader_id", "candidate_name",
                                                     "election_date", "round", "vote_share", "runner_up_vote_share", "turnout"]]
    tm = term_map[term_map["election_id"].notna()][["term_id", "election_id"]]
    df = df.merge(tm, on="term_id", how="left")
    df = df.merge(winners.rename(columns={"round": "election_round", "vote_share": "votes_received_share"}),
                   on="election_id", how="left", suffixes=("", "_w"))
    df["votes_received"] = np.nan  # raw vote counts not available in this pass (only shares, for the curated subset)
    df["vote_share"] = df["votes_received_share"]
    df["winning_margin"] = df["vote_share"] - df["runner_up_vote_share"]

    # derived analysis fields
    df["term_length_years"] = np.nan  # requires day-precision on both ends; computed properly below
    def term_years(row):
        try:
            s = pd.Timestamp(str(row["term_start"])[:10]) if len(str(row["term_start"])) >= 4 else None
            e = pd.Timestamp(str(row["term_end"])[:10]) if pd.notna(row["term_end"]) else pd.Timestamp("2026-08-09")
            if s is None:
                return np.nan
            return round((e - s).days / 365.25, 2)
        except Exception:
            return np.nan
    df["term_length_years"] = df.apply(term_years, axis=1)

    def decade(row):
        try:
            y = int(str(row["term_start"])[:4])
            return f"{(y//10)*10}s"
        except Exception:
            return None
    df["decade"] = df.apply(decade, axis=1)

    def era(row):
        try:
            y = int(str(row["term_start"])[:4])
        except Exception:
            return None
        if y <= 1945:
            return "1926-1945"
        if y <= 1969:
            return "1946-1969"
        if y <= 1989:
            return "1970-1989"
        if y <= 2009:
            return "1990-2009"
        return "2010-2026"
    df["era"] = df.apply(era, axis=1)

    df["reelection"] = df["term_number"] > 1
    df["directly_elected"] = df["selection_method"] == "DIRECT_POPULAR_VOTE"
    df["age_group_at_term_start"] = np.nan  # depends on age_at_term_start, unavailable
    df["education_category"] = np.nan
    df["occupation_category"] = np.nan

    df["source_count"] = 1  # single-source pipeline throughout this pass

    final_cols = [
        "term_id", "leader_id", "leader_name", "country_id", "country",
        "term_start", "term_end", "days_in_office", "term_number", "acting", "interim",
        "birth_date", "age_at_term_start", "gender", "place_of_birth", "nationality",
        "education_level", "main_university", "main_field_of_study", "degree",
        "primary_occupation", "military_background", "academic_background",
        "legal_background", "business_background",
        "party_id", "party_name", "party_family_broad", "party_family_detailed",
        "left_right_score_raw", "left_right_scale_raw", "left_right_score_0_10",
        "ideology_source", "ideology_year", "ideology_comparable",
        "selection_method", "election_id", "election_date", "election_round",
        "votes_received", "vote_share", "runner_up_vote_share", "winning_margin", "turnout",
        "reelection", "term_length_years", "decade", "era", "directly_elected",
        "age_group_at_term_start", "education_category", "occupation_category",
        "source_count", "verification_status",
    ]
    for c in final_cols:
        if c not in df.columns:
            df[c] = np.nan
    if "days_in_office" not in df.columns:
        df["days_in_office"] = np.nan

    final = df[final_cols].copy()
    final.to_csv("../data/processed/european_presidential_terms_1926_2026.csv", index=False)
    print(f"\nFINAL DATASET: european_presidential_terms_1926_2026.csv - {len(final)} rows x {len(final.columns)} columns")

    return final, terms_clean, parties, affiliations, elections, countries, leaders


if __name__ == "__main__":
    main()
