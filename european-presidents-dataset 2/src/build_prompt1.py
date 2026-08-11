"""
Orchestrates Prompt-1 raw data generation:
 - data/raw/countries_compiled_raw.csv (via countries_data.py)
 - data/raw/presidential_terms_raw.csv
 - data/raw/leaders_raw.csv (deduplicated leader roster; biographical fields
   mostly NaN in this pass - see README for coverage notes)
 - data/raw/leaders_education_raw.csv (mostly empty scaffold in this pass)
 - data/raw/leaders_occupations_raw.csv (mostly empty scaffold in this pass)
"""
import pandas as pd
from countries_data import build_countries_df
from presidents_data import build_terms_df, TERMS
from presidents_data_2 import TERMS_2
from utils import now_iso

TERMS.extend(TERMS_2)

RETRIEVED = now_iso()


def main():
    countries_df = build_countries_df()
    countries_df.to_csv("../data/raw/countries_compiled_raw.csv", index=False)
    print(f"countries_compiled_raw.csv: {len(countries_df)} rows")

    country_id_lookup = dict(zip(countries_df["country_name"], countries_df["country_id"]))
    terms_df = build_terms_df(country_id_lookup)
    terms_df.to_csv("../data/raw/presidential_terms_raw.csv", index=False)
    print(f"presidential_terms_raw.csv: {len(terms_df)} rows")

    # ---- leaders.csv: dedupe by leader_id, keep first occurrence's name ----
    leaders = (
        terms_df[["leader_id", "leader_name"]]
        .drop_duplicates(subset=["leader_id"])
        .reset_index(drop=True)
    )
    leaders["wikidata_id"] = None
    leaders["birth_date"] = None
    leaders["death_date"] = None
    leaders["gender"] = None
    leaders["place_of_birth"] = None
    leaders["country_of_birth"] = None
    leaders["nationality"] = None
    leaders["occupation_raw"] = None
    leaders["source_name"] = "Not individually researched in this pass (see README known limitations)"
    leaders["source_url"] = None
    leaders["retrieved_at"] = RETRIEVED
    leaders = leaders[[
        "leader_id", "wikidata_id", "leader_name", "birth_date", "death_date", "gender",
        "place_of_birth", "country_of_birth", "nationality", "occupation_raw",
        "source_name", "source_url", "retrieved_at",
    ]]
    leaders.to_csv("../data/raw/leaders_raw.csv", index=False)
    print(f"leaders_raw.csv: {len(leaders)} unique leaders")

    # ---- education / occupation scaffolds (empty in this pass, correct schema) ----
    edu_cols = ["leader_id", "institution", "institution_wikidata_id", "education_level",
                "field_of_study", "degree", "graduation_year", "source_name", "source_url", "retrieved_at"]
    pd.DataFrame(columns=edu_cols).to_csv("../data/raw/leaders_education_raw.csv", index=False)

    occ_cols = ["leader_id", "occupation_raw", "occupation_wikidata_id", "source_name", "source_url", "retrieved_at",
                "military_background", "academic_background", "legal_background", "business_background", "civil_service_background"]
    pd.DataFrame(columns=occ_cols).to_csv("../data/raw/leaders_occupations_raw.csv", index=False)
    print("leaders_education_raw.csv / leaders_occupations_raw.csv: scaffolds written (0 rows - not researched in this pass)")

    # ---- quick summary ----
    print("\n=== SUMMARY ===")
    print("Countries/states:", len(countries_df))
    print("Presidential terms:", len(terms_df))
    print("Unique leaders:", len(leaders))
    print("Countries with term data:", terms_df["country"].nunique())
    covered = set(terms_df["country"].unique())
    all_country_names = set(countries_df["country_name"].unique())
    not_covered = sorted(all_country_names - covered)
    print(f"\nCountries/states WITHOUT term data ({len(not_covered)}):")
    for c in not_covered:
        print(" -", c)


if __name__ == "__main__":
    main()
